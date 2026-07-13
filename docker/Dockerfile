FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

# MAJ
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv openjdk-17-jdk wget curl git unzip vim procps && rm -rf /var/lib/apt/lists/*

# variables java 
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH=$JAVA_HOME/bin:$PATH

# SPARK
ENV SPARK_VERSION=3.5.6
ENV HADOOP_VERSION=3

RUN wget https://archive.apache.org/dist/spark/spark-${SPARK_VERSION}/spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz && tar -xzf spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz && mv spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION} /opt/spark && rm spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz
 
ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH
 
WORKDIR /workspace
 
COPY requirements.txt .
RUN pip3 install --break-system-packages --no-cache-dir -r requirements.txt
 
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
 
ENTRYPOINT ["/entrypoint.sh"]

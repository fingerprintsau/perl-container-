#!/usr/bin/env perl
use strict;
use warnings;

# Runs inside the container only - nothing leaks to the host
print "Hello from Perl inside the container\n";
print "Perl version: $]\n";
print "Time: " . localtime() . "\n";
print "Args: @ARGV\n" if @ARGV;

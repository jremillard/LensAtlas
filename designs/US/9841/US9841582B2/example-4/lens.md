# Wide-angle lens, 6 elements, 2.93 mm, f/2.28

- lens: US9841582B2/example-4
- source: US9841582B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.28
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 7 aspheric surfaces. The focal length is 2.93 mm at f/2.28, with a half field of
59.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.222 | 1.22 | 1.755 / 52.32 | element 1 |
| 2 | 3.6043 | 1.7247 | air |  |
| 3 | -8.0073 | 0.71 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 6.6367 | 1.0739 | air | asphere |
| 5 | 8.1301 | 3.9726 | 1.717 / 47.93 | element 3 |
| 6 | -5.4405 | 0.4368 | air |  |
| 7 | infinity | 1.323 | air | stop |
| 8 | 4.4644 | 0.7 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 1.962 | 3.2494 | 1.53409 / 55.87 | element 5, asphere |
| 10 | -4.9715 | 0.28 | air | asphere |
| 11 | -8.6146 | 0.559 | 1.6336 / 23.61 | element 6, asphere |
| 12 | 209.647 | 3.2017 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -10.385159 | 7.8858892E-16 | 4.6582837E-02 | -6.6942031E-02 | 6.509093E-02 | -3.572686E-02 | 8.851643E-03 | 3.5350055E-04 |
| 4 | -7.154362 | -6.2455731E-16 | 6.5975069E-02 | -1.1741462E-01 | 1.7000707E-01 | -1.4874607E-01 | 8.0560749E-02 | -2.4347205E-02 |
| 8 | -2.1696276 | 1.3528746E-16 | 4.9322119E-03 | -1.5408806E-02 | 3.0849152E-02 | -3.242652E-02 | 1.7838095E-02 | -1.9203904E-03 |
| 9 | -1.88931829 | 4.3988682E-16 | 3.0023608E-02 | -6.3238478E-02 | 4.3725721E-02 | 3.6388221E-02 | -7.5111589E-02 | 4.1698063E-02 |
| 10 | -3.3304536 | -2.4490072E-15 | -8.2132398E-02 | 2.2614111E-01 | -4.2189649E-01 | 4.4161138E-01 | -2.2696979E-01 | 1.8374232E-02 |
| 11 | 7.0518613 | 6.9657129E-18 | -8.7125092E-02 | 2.2413396E-02 | 4.8714369E-03 | -7.0908031E-03 | 1.3522069E-02 | 2.415241E-03 |
| 12 | -4.5334187 | 3.6986658E-18 | -3.7998609E-02 | -2.3416409E-02 | 2.595281E-02 | 1.5650304E-02 | -1.625151E-02 | -3.173459E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -7.204308E-04 | 1.3249326E-04 | 4.8904785E-06 | -4.6262032E-06 | 5.163335E-07 | 2.1415602E-08 | -1.0825903E-08 |
| 4 | 3.3113842E-04 | 3.0107378E-03 | -1.0622125E-03 | 4.2758069E-05 | 5.539316E-05 | -1.1998272E-05 | 2.5789013E-07 |
| 8 | -3.801006E-03 | 2.1715905E-03 | -7.9232758E-05 | -3.151293E-04 | 8.2768423E-05 | 1.5359386E-05 | -7.9965579E-06 |
| 9 | 3.0557076E-04 | -1.0726727E-02 | 4.4105575E-03 | 1.9308388E-04 | -6.5470688E-04 | 1.3636242E-04 | 2.8673344E-05 |
| 10 | 4.0880215E-02 | -1.9411449E-02 | 9.9994399E-04 | 1.7213288E-03 | -5.0296607E-04 | -9.3864337E-07 | 2.6367742E-05 |
| 11 | -7.3833708E-03 | -6.9665197E-04 | 2.0423413E-03 | 1.4180151E-04 | -3.3890924E-04 | -1.8222588E-05 | 3.3785987E-05 |
| 12 | 6.4074325E-03 | -6.0389388E-05 | -1.5364047E-03 | 1.2672463E-04 | 2.3467005E-04 | -2.1298781E-05 | -2.2630441E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 8.9313763E-10 | 3.2600821E-11 | -9.3112078E-12 | 4.0934404E-13 |
| 4 | 1.9896537E-07 | -3.7366728E-08 | 4.7991711E-09 | -3.1188369E-10 |
| 8 | 2.0570356E-08 | 2.7867952E-07 | -1.4337811E-08 | -2.5849975E-09 |
| 9 | -1.2829391E-05 | 3.1761564E-07 | 3.4772394E-07 | -3.6247201E-08 |
| 10 | -4.6694481E-06 | -1.3207337E-07 | 1.2634566E-07 | -1.0961453E-08 |
| 11 | 1.284243E-06 | -1.8659604E-06 | -3.7369794E-08 | 4.3896599E-08 |
| 12 | 1.5202135E-06 | 1.2534699E-06 | -4.1319212E-08 | -3.0105498E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

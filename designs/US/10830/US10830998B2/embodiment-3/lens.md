# Miniature camera lens, 5 elements, 3.56 mm, f/2.13

- lens: US10830998B2/embodiment-3
- source: US10830998B2
- example: Embodiment 3, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.13
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
lens and imaging device having the same". It has 5 elements and 9 aspheric surfaces. The focal
length is 3.56 mm at f/2.13, with a half field of 39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.828 | 0.64 | 1.5439 / 56 | element 1, asphere |
| 3 | -54.691 | 0.099 | air | asphere |
| 4 | -35.277 | 0.292 | 1.6613 / 20.4 | element 2, asphere |
| 5 | 6.949 | 0.819 | air | asphere |
| 6 | -18.634 | 0.982 | 1.5439 / 56 | element 3, asphere |
| 7 | -1.331 | 0.101 | air | asphere |
| 8 | 13.093 | 0.319 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 2.105 | 0.509 | air | asphere |
| 10 | infinity | 0.27 | 1.60176 / 30.8 | element 5 |
| 11 | 2.069 | 0.527 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3235 | -3.6517E-03 | -1.706E-02 | -1.7544E-03 | -1.5491E-02 | -1.4575E-02 | 1.9754E-03 | -1.4028E-02 |
| 3 | 0 | 3.4959E-03 | -7.1909E-02 | -3.2646E-02 | -3.5137E-02 | -1.0286E-02 | 2.6137E-02 | 1.1472E-02 |
| 4 | 0 | 9.1319E-03 | 1.6249E-02 | 1.3456E-02 | 1.3373E-03 | -2.2015E-02 | -9.9831E-03 | 7.4084E-03 |
| 5 | -0.074767 | 1.016E-02 | 8.4412E-02 | 4.8676E-02 | 2.8424E-03 | -2.066E-02 | -4.6266E-03 | 4.5227E-03 |
| 6 | 0 | -1.6879E-02 | -2.1114E-02 | -2.2275E-03 | 1.6175E-03 | 1.6132E-03 | -1.7685E-03 | 2.4002E-03 |
| 7 | -2.8881 | -4.5392E-02 | -1.0048E-02 | -5.9563E-03 | -5.0175E-04 | 3.6464E-03 | -6.3119E-04 | -4.5998E-04 |
| 8 | 0 | -4.5994E-02 | -6.3021E-02 | -1.2166E-03 | 1.2461E-02 | -7.9719E-03 | 2.8232E-03 | 1.1701E-03 |
| 9 | -4.3332 | 1.3829E-02 | -3.779E-02 | 8.3066E-04 | 2.6434E-03 | 7.7108E-04 | 1.4175E-04 | -1.4231E-04 |
| 11 | -8.3376 | -1.526E-02 | -1.7808E-02 | 2.6282E-03 | 7.1056E-05 | 2.2719E-04 | -6.8108E-05 | -3.2351E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -2.1457E-02 | -3.7177E-03 | -2.8293E-03 | 4.6498E-03 | 1.8758E-04 | -3.4033E-03 | -6.1213E-04 |
| 3 | -9.0119E-03 | -5.3777E-03 | -5.9039E-03 | -1.9201E-02 | -1.8349E-03 | 4.3194E-03 | 2.2911E-02 |
| 4 | 7.8781E-03 | 7.8579E-03 | 1.0108E-02 | 1.2522E-02 | 3.5196E-03 | 4.942E-03 | -3.7654E-03 |
| 5 | 4.6719E-03 | 1.6253E-03 | -2.2937E-03 | 4.1651E-03 | 1.3227E-03 | -5.6559E-04 | 5.4208E-03 |
| 6 | -5.2074E-04 | -1.9984E-04 | -6.968E-05 | 8.5472E-05 | 1.2172E-04 | -5.9006E-05 | -2.5193E-05 |
| 7 | 2.3298E-04 | 1.473E-04 | 2.1656E-04 | 1.0043E-04 | 7.2934E-07 | 1.6861E-05 | -1.0007E-05 |
| 8 | 9.1213E-04 | -8.3831E-04 | 1.6082E-06 | 1.3917E-04 | -1.6581E-05 | -2.8479E-05 | 1.4669E-05 |
| 9 | -3.5428E-05 | -1.779E-05 | 8.1171E-06 | 1.503E-06 | -8.0596E-08 | -1.8485E-07 | -1.3518E-09 |
| 11 | -3.4162E-06 | 1.0263E-06 | -2.8344E-07 | 5.077E-07 | 5.4455E-08 | 2.46E-09 | -3.0817E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | -8.4593E-03 | 4.7718E-03 | -3.1031E-03 | 1.1754E-02 |
| 3 | 1.8826E-02 | 1.6076E-02 | -2.196E-03 | -3.6342E-02 |
| 4 | 1.1973E-03 | -7.0176E-03 | -7.7241E-03 | 2.2587E-03 |
| 5 | 5.989E-03 | 3.1307E-03 | -2.8299E-03 | -1.0096E-02 |
| 6 | -7.614E-06 | 7.9453E-06 | 1.3656E-05 | -3.235E-06 |
| 7 | -5.8601E-06 | -3.031E-06 | 1.7539E-07 | -1.1121E-06 |
| 8 | -1.1209E-05 | 5.6089E-07 | 3.1847E-06 | -8.7551E-07 |
| 9 | -3.0976E-09 | -4.7272E-10 | -1.4167E-09 | 8.2341E-10 |
| 11 | -3.1073E-09 | -2.6231E-10 | -1.5014E-10 | -7.1136E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.1 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.8451): the printed height is that without distortion.

# Telephoto lens, 6 elements, 14.46 mm, f/2.8

- lens: US11391919B2/embodiment-2
- source: US11391919B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.46
- f_number: 2.8
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.46 mm at f/2.8, with a half field of 9.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.336 | air |  |
| 2 | 3.267 | 2.321 | 1.545 / 56.1 | element 1, asphere |
| 3 | -40.351 | 0.037 | air | asphere |
| 4 | -19.995 | 0.419 | 1.584 / 28.2 | element 2, asphere |
| 5 | 12.262 | 0.343 | air | asphere |
| 6 | 7.598 | 0.325 | 1.693 / 33.7 | element 3, asphere |
| 7 | 2.569 | 0.354 | air | asphere |
| 8 | infinity | 0.035 | air | stop |
| 9 | 4.899 | 1.213 | 1.633 / 63.8 | element 4, asphere |
| 10 | -19.252 | 0.476 | air | asphere |
| 11 | -5.511 | 0.34 | 1.607 / 26.6 | element 5, asphere |
| 12 | 7.847 | 0.116 | air | asphere |
| 13 | infinity | -0.066 | air |  |
| 14 | 6.439 | 1.505 | 1.705 / 14 | element 6, asphere |
| 15 | 100 | 3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 2.951 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.43687 | 1.2861E-03 | 9.7991E-05 | 3.3298E-05 | -1.0621E-05 | 2.3848E-06 | -2.5261E-07 | 1.3E-08 |
| 3 | -98.208 | 7.4365E-03 | -4.9633E-03 | 1.8372E-03 | -2.0033E-04 | -3.7726E-05 | 1.1111E-05 | -7.3619E-07 |
| 4 | 68.316 | 3.7264E-02 | -2.5603E-02 | 1.0823E-02 | -2.6271E-03 | 3.598E-04 | -2.5488E-05 | 7.9267E-07 |
| 5 | 23.288 | 5.2146E-02 | -4.2342E-02 | 1.698E-02 | -3.4882E-03 | 1.1183E-04 | 6.6378E-05 | -6.7601E-06 |
| 6 | -69.391 | -3.3764E-02 | -5.4477E-03 | 1.172E-02 | -4.9924E-03 | 9.4929E-04 | -7.29E-05 | 8.2725E-07 |
| 7 | -7.3091 | -4.721E-02 | 1.5953E-02 | 1.9524E-03 | -2.2082E-03 | 6.0401E-04 | -6.0875E-05 | 0 |
| 9 | -20.499 | 1.7174E-02 | -5.6438E-03 | 2.4385E-03 | -2.5765E-04 | 9.1168E-06 | 0 | 0 |
| 10 | -97.502 | 2.4287E-02 | -1.248E-02 | 2.5987E-04 | 9.6057E-04 | -2.4334E-04 | 0 | 0 |
| 11 | -54.576 | -8.0532E-03 | -2.79E-02 | 1.9054E-03 | 3.9399E-03 | -1.9842E-03 | 3.3133E-04 | 0 |
| 12 | 14.76 | -2.1698E-02 | 5.8186E-03 | -1.4195E-02 | 7.9878E-03 | -1.8092E-03 | 1.6108E-04 | 0 |
| 14 | -30.884 | -2.2221E-02 | 3.5844E-02 | -2.709E-02 | 1.0811E-02 | -2.1549E-03 | 1.7274E-04 | 0 |
| 15 | -88.749 | -5.5591E-03 | 1.6928E-03 | 3.5964E-05 | -2.8132E-04 | 1.3091E-04 | -2.7485E-05 | 2.2218E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.46 | mm | 0.0578 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.65 | mm | 0.0452 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.95 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.75 | mm | 0.046 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.7 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

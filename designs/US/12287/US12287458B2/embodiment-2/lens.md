# Camera lens, 5 elements, 30.76 mm, f/3.4

- lens: US12287458B2/embodiment-2
- source: US12287458B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.76
- f_number: 3.4
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 30.76 mm at f/3.4, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.865 | 3.6 | 1.545 / 56.1 | element 1, asphere |
| 2 | -228.092 | 0.078 | air | asphere |
| 3 | infinity | 2.216 | air | stop |
| 4 | -53.311 | 1.675 | 1.679 / 18.4 | element 2, asphere |
| 5 | 11.883 | 0.469 | air | asphere |
| 6 | -132.31 | 2.798 | 1.614 / 26 | element 3, asphere |
| 7 | -18.172 | 0.464 | air | asphere |
| 8 | 7.699 | 1.756 | 1.66 / 20.4 | element 4, asphere |
| 9 | 9.05 | 1.224 | air | asphere |
| 10 | 5.74 | 0.779 | 1.534 / 56 | element 5, asphere |
| 11 | 4.788 | 10 | air | asphere |
| 12 | infinity | 0.56 | 1.517 / 64.2 |  |
| 13 | infinity | 5.957 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13308 | 8.2497E-08 | -2.9068E-06 | 2.9662E-07 | -1.7249E-08 | 4.8577E-10 | -6.7965E-12 | 0 |
| 2 | 50 | 1.0424E-05 | 5.9975E-06 | 1.3628E-07 | -3.485E-08 | 1.2224E-09 | -1.9042E-11 | 0 |
| 4 | -7.4366 | -2.0575E-03 | 2.3862E-04 | -1.6854E-05 | 6.9977E-07 | -1.6671E-08 | 1.5441E-10 | 0 |
| 5 | -8.9604 | -3.7062E-03 | 5.1337E-04 | -4.4442E-05 | 2.2E-06 | -5.5963E-08 | 5.4098E-10 | 0 |
| 6 | 50 | -4.5267E-04 | 2.2003E-04 | -2.3879E-05 | 1.2352E-06 | -2.2187E-08 | -1.8721E-10 | 7.059E-12 |
| 7 | -69.368 | 2.9644E-04 | -1.0693E-05 | -2.9664E-06 | 5.6599E-07 | -3.7415E-08 | 1.2484E-09 | -1.6107E-11 |
| 8 | -5.0299 | 1.0339E-03 | -1.5921E-04 | 1.651E-05 | -1.0773E-06 | 4.199E-08 | -8.0006E-10 | 4.9769E-12 |
| 9 | -20.675 | 1.6359E-03 | -2.2328E-04 | 2.6137E-05 | -2.1449E-06 | 1.0706E-07 | -2.6703E-09 | 2.4415E-11 |
| 10 | -6.983 | -8.9117E-04 | -1.8407E-04 | 2.1176E-05 | -1.689E-06 | 9.4962E-08 | -2.873E-09 | 3.4057E-11 |
| 11 | -3.0456 | -2.0288E-03 | 1.8788E-05 | -5.3182E-07 | 1.6807E-07 | -7.0935E-09 | 5.6436E-11 | 8.9925E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.76 | mm | 0.123 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.13 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.16 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 51.52 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -75.5 | mm | 0.604 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

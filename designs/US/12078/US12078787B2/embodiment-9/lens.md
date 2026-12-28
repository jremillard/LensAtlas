# Telephoto lens, 5 elements, 19.09 mm, f/2.95

- lens: US12078787B2/embodiment-9
- source: US12078787B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.09
- f_number: 2.95
- half_field_deg: 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 19.09 mm at
f/2.95, with a half field of 10.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 9.355 | 0.943 | 1.548 / 45.8 | element 1, asphere |
| 3 | 21.151 | 0.398 | air | asphere |
| 4 | 8.093 | 2.311 | 1.544 / 56 | element 2, asphere |
| 5 | -17.692 | 0.06 | air | asphere |
| 6 | 16.803 | 1.683 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.41 | 1.801 | air | asphere |
| 8 | -3.553 | 0.872 | 1.544 / 56 | element 4, asphere |
| 9 | -3.459 | 0.097 | air | asphere |
| 10 | 16.442 | 0.534 | 1.73 / 16 | element 5, asphere |
| 11 | 29.207 | 9.295 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.829 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.98296 | -6.9035E-04 | 6.5936E-05 | -5.0275E-06 | 1.4895E-06 | -1.424E-07 | 5.469E-09 |
| 3 | -41.039 | -6.5006E-04 | -3.6184E-05 | 2.2985E-05 | -1.4284E-06 | -2.9182E-08 | 5.0085E-09 |
| 4 | -0.7028 | 1.1136E-03 | -2.1773E-04 | 3.7036E-05 | -3.565E-06 | 9.7656E-08 | 1.6992E-10 |
| 5 | -92.123 | 1.836E-03 | -5.254E-04 | 7.7166E-05 | -5.2844E-06 | -2.3164E-08 | 1.009E-08 |
| 6 | -50 | -2.9241E-03 | 1.1232E-04 | -3.8454E-06 | 6.893E-06 | -9.62E-07 | 3.7968E-08 |
| 7 | -0.8416 | -9.171E-03 | 1.7613E-03 | -3.4776E-04 | 6.1773E-05 | -5.1586E-06 | 1.4323E-07 |
| 8 | -0.14182 | 9.2451E-03 | -2.1888E-04 | -1.266E-04 | 5.3977E-05 | -6.7663E-06 | 2.8671E-07 |
| 9 | -2.5949 | 1.042E-03 | 1.894E-04 | -1.064E-04 | 3.0511E-05 | -3.7284E-06 | 1.5836E-07 |
| 10 | 19.827 | -9.614E-03 | 1.2069E-03 | -6.3863E-05 | -6.9703E-06 | 1.2386E-06 | -4.7336E-08 |
| 11 | -7.0082 | -1.0404E-02 | 1.5608E-03 | -1.5623E-04 | 8.3812E-06 | -6.1185E-08 | -3.3248E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.09 | mm | 0.0764 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 29.76 | mm | 0.238 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.54 | mm | 0.0843 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.04 | mm | 0.0563 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 56.33 | mm | 0.451 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 50.64 | mm | 0.405 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

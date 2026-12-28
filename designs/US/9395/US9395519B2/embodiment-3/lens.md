# Miniature camera lens, 6 elements, 4.77 mm, f/2.05

- lens: US9395519B2/embodiment-3
- source: US9395519B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.77 mm at f/2.05, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 2.031 | 0.445 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.077 | 0.118 | air | asphere |
| 4 | 3.327 | 0.54 | 1.544 / 55.9 | element 2, asphere |
| 5 | -9.644 | 0.05 | air | asphere |
| 6 | -28.208 | 0.338 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.88 | 0.412 | air | asphere |
| 8 | 10.417 | 0.423 | 1.639 / 23.5 | element 4, asphere |
| 9 | 9.282 | 0.512 | air | asphere |
| 10 | 6.045 | 1.143 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.308 | 0.114 | air | asphere |
| 12 | -4.518 | 0.45 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.183 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.037656 | -1.7569E-02 | 4.3248E-04 | -5.5881E-03 | -8.21E-04 | 0 | 0 | 0 |
| 3 | -4.0572 | -9.2509E-02 | -3.3325E-03 | 1.6583E-02 | 4.4011E-03 | -3.0768E-03 | 0 | 0 |
| 4 | -25.726 | -4.1328E-02 | -1.1159E-01 | 1.3464E-01 | -4.2086E-02 | 6.026E-04 | 0 | 0 |
| 5 | -7.6552 | -1.1402E-01 | 1.462E-01 | -1.232E-01 | 4.6031E-02 | -7.6147E-03 | 0 | 0 |
| 6 | -90 | -6.5178E-02 | 1.9581E-01 | -2.3639E-01 | 1.0653E-01 | -1.2948E-02 | -8.8952E-04 | 0 |
| 7 | 5.514 | -2.5542E-02 | 9.3731E-02 | -1.4563E-01 | 1.0072E-01 | -3.5114E-02 | 5.8677E-03 | 0 |
| 8 | -87.331 | -1.0078E-01 | 7.064E-02 | -3.6773E-02 | 1.6036E-02 | -3.713E-03 | 0 | 0 |
| 9 | -39.939 | -1.1949E-01 | 7.0091E-02 | -4.3615E-02 | 2.1956E-02 | -4.9155E-03 | 3.0277E-04 | 0 |
| 10 | 5.8643 | -2.8447E-02 | 1.1764E-02 | -1.0226E-02 | 1.9102E-03 | 5.1862E-06 | -1.8662E-05 | 0 |
| 11 | -8.316 | 8.3327E-03 | 3.3965E-02 | -2.237E-02 | 6.2791E-03 | -9.2701E-04 | 6.9961E-05 | -2.1281E-06 |
| 12 | 1.1301 | -1.2301E-02 | -8.1138E-04 | 4.7591E-03 | -1.4488E-03 | 1.9505E-04 | -1.2903E-05 | 3.4924E-07 |
| 13 | -8.2477 | -4.2869E-02 | 1.2146E-02 | -2.7789E-03 | 4.1577E-04 | -3.7929E-05 | 1.9015E-06 | -3.9757E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.55 | mm | 0.0764 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -155.93 | mm | 1.25 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

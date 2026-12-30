# Miniature camera lens, 6 elements, 4.335 mm, f/2.2

- lens: US10429610B2/table-1
- source: US10429610B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.335
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.335 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.941 | 0.455 | 1.7130 / 53.87 | element 1, asphere |
| 2 | 6.652 | 0.046 | air | asphere |
| 3 | 6.549 | 0.253 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.189 | 0.391 | air | asphere |
| 5 | -18.957 | 0.705 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.656 | 0.328 | air | asphere |
| 7 | -3.604 | 0.317 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -12.033 | 0.316 | air | asphere |
| 9 | 3.816 | 0.524 | 1.7130 / 53.87 | element 5, asphere |
| 10 | -13.510 | 0.83 | air | asphere |
| 11 | -1.491 | 0.296 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -9.179 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.176 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.45185 | 3.006E-03 | -6.2995E-03 | -1.8916E-02 | 7.0816E-04 | -9.9368E-03 | 4.7159E-03 | -7.6611E-03 |
| 2 | 15.355 | -1.2761E-01 | 9.0204E-02 | -3.6394E-02 | -3.51E-02 | 7.0592E-03 | 4.75E-03 | -3.2906E-03 |
| 3 | 31.052 | -1.5256E-01 | 1.9028E-01 | -5.5824E-02 | -2.7038E-02 | 5.4567E-03 | 9.0849E-03 | -5.1562E-03 |
| 4 | 5.5428 | -3.379E-02 | 7.3255E-02 | -2.6578E-02 | 2.0168E-02 | -3.2721E-02 | 4.2103E-02 | -2.1622E-02 |
| 5 | 0 | -6.8809E-02 | -1.5363E-02 | -1.3862E-02 | -1.1942E-02 | 3.4038E-02 | -1.8936E-02 | 1.8443E-02 |
| 6 | -24.305 | -7.446E-02 | -1.9137E-02 | 1.0152E-02 | 6.5766E-03 | -1.285E-02 | 9.421E-03 | -1.1724E-03 |
| 7 | -29.537 | -1.2693E-01 | 7.1327E-02 | -1.376E-02 | -2.1754E-04 | 2.5506E-03 | -1.2825E-03 | 9.4631E-05 |
| 8 | -7.8418 | -1.211E-01 | 5.9871E-02 | -1.2133E-03 | -2.126E-03 | -3.1964E-04 | 1.1448E-04 | -1.3927E-06 |
| 9 | -1.1238 | -6.0155E-02 | 7.4847E-04 | 6.0671E-04 | -9.1888E-04 | 5.8063E-04 | -1.9426E-04 | 2.0449E-05 |
| 10 | 0 | 2.7076E-02 | -2.8764E-02 | 8.9405E-03 | -1.5894E-03 | 1.6865E-04 | -1.6725E-05 | 1.0829E-06 |
| 11 | -1.7234 | 2.2091E-02 | -1.5703E-02 | 5.8171E-03 | -9.9035E-04 | 8.9637E-05 | -4.2319E-06 | 8.3989E-08 |
| 12 | -15.768 | 4.6159E-03 | -8.3231E-03 | 2.6504E-03 | -5.1177E-04 | 5.2726E-05 | -2.6549E-06 | 5.9698E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.335 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.

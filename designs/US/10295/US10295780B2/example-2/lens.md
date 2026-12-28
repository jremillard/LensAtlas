# Telephoto lens, 16 elements, 81.88 mm, f/2.88

- lens: US10295780B2/example-2
- source: US10295780B2
- example: Example 2, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.88
- f_number: 2.88
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 16 elements and 4 aspheric surfaces. The focal length is 81.88 mm at f/2.88, with a half field
of 9.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.2438 | 4.84 | 1.6968 / 55.53 | element 1 |
| 2 | -137.6965 | 0.2 | air |  |
| 3 | 69.524 | 4.53 | 1.53775 / 74.7 | element 2 |
| 4 | -151.9751 | 0.9 | air |  |
| 5 | -87.6879 | 1.25 | 1.64769 / 33.79 | element 3 |
| 6 | 32.7899 | 1.1 | air |  |
| 7 | 29.5345 | 5.68 | 1.61881 / 63.85 | element 4, asphere |
| 8 | -134.857 | 2.61 | air | asphere |
| 9 | -115.0114 | 1.2 | 1.58313 / 59.46 | element 5, asphere |
| 10 | 24.103 | 3.23 | air | asphere |
| 11 | -73.9229 | 1.01 | 1.7495 / 35.33 | element 6 |
| 12 | 31.6802 | 3.68 | 2.00069 / 25.46 | element 7 |
| 13 | -244.8243 | 18.96 | air |  |
| 14 | infinity | 21.53 | air | stop |
| 15 | 137.208 | 3.15 | 1.43875 / 94.66 | element 8 |
| 16 | -39.6269 | 0.1 | air |  |
| 17 | 38.2293 | 3.73 | 1.497 / 81.54 | element 9 |
| 18 | -63.8847 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | -266.2967 | 6.5 | air |  |
| 20 | -470.0791 | 2.07 | 1.95906 / 17.47 | element 11 |
| 21 | -55.5537 | 0.96 | 1.7432 / 49.34 | element 12 |
| 22 | 29.1706 | 2.2 | air |  |
| 23 | -181.5881 | 0.94 | 1.53775 / 74.7 | element 13 |
| 24 | 39.858 | 3.6 | air |  |
| 25 | 97.6627 | 2.32 | 1.7725 / 49.6 | element 14 |
| 26 | -193.9481 | 0.1 | air |  |
| 27 | 34.6764 | 4.8 | 1.816 / 46.62 | element 15 |
| 28 | -104.7593 | 1.07 | 1.92286 / 18.9 | element 16 |
| 29 | 110.7794 | 27.73 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -4.0798216E-07 | -7.8209541E-09 | 7.7762349E-11 | 3.6176441E-14 | 3.2621964E-16 | 4.446742E-18 | -3.0154374E-20 |
| 8 | 0 | 1.999299E-06 | -2.4236319E-09 | 1.7868584E-11 | 5.3856264E-13 | -5.5318134E-17 | -5.7273579E-18 | -5.5983798E-20 |
| 9 | 0 | -3.9904281E-06 | 3.1907018E-08 | 1.4097739E-10 | -3.4209857E-12 | -1.3381521E-14 | 4.2398535E-16 | -9.6428247E-19 |
| 10 | 0 | -5.9625976E-06 | -8.4879182E-09 | 9.9835922E-10 | -1.3381427E-11 | 3.9216258E-14 | 3.8370471E-16 | -1.334068E-18 |

| surface | A18 | A20 |
|---|---|---|
| 7 | -1.2405642E-22 | 1.6990698E-24 |
| 8 | 4.2849847E-22 | 5.6681656E-25 |
| 9 | -1.1565781E-20 | 4.6482568E-23 |
| 10 | -8.4565741E-21 | 2.0713639E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.88 | mm | 0.328 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

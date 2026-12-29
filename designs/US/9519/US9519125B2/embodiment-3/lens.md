# Zoom lens, 9 elements, 4.45 to 47.85 mm, f/3.29 to 6.67

- lens: US9519125B2/embodiment-3
- source: US9519125B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 47.85
- f_number: 3.29 to 6.67
- half_field_deg: 41.44 to 4.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 4.45 to 47.85 mm at
f/3.29 to 6.67, with a half field of 41.44 to 4.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 3.29 | 41.44 | 0.74 | 14.1 | 3.53 | 3.79 |
| 2 | 15.78 | 5.42 | 13.98 | 8.85 | 5.37 | 12.01 | 2.96 |
| 3 | 47.85 | 6.67 | 4.69 | 18.28 | 0.51 | 16.3 | 2.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.289 | 0.68 | 2.001 / 29.13 | element 1 |
| 2 | 12.012 | 3.33 | 1.6968 / 55.46 | element 2 |
| 3 | 375.954 | d3 | air |  |
| 4 | -76.08 | 0.5 | 1.8061 / 40.73 | element 3 |
| 5 | 5.392 | 1.88 | air |  |
| 6 | 19.818 | 0.7 | 1.5312 / 56.51 | element 4, asphere |
| 7 | 8.04 | 0.1 | air | asphere |
| 8 | 7.321 | 1.42 | 2.1042 / 17.02 | element 5 |
| 9 | 10.82 | d9 | air |  |
| 10 | 4.838 | 1.98 | 1.5892 / 60.62 | element 6, asphere |
| 11 | -12.275 | 0.12 | air | asphere |
| 12 | 7.348 | 1.12 | 1.8061 / 33.27 | element 7 |
| 13 | -147.73 | 0.36 | 1.8052 / 25.46 | element 8 |
| 14 | 3.542 | d14 | air |  |
| 15 | 34.501 | 1.7 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -13.948 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 16.59665 | -1.65337E-03 | 8.28415E-05 | -2.38282E-06 | 3.63792E-08 |
| 7 | 1.34197 | -2.13193E-03 | 1.04651E-04 | -4.07091E-06 | 6.34056E-08 |
| 10 | -0.71367 | -4.46683E-04 | 5.25959E-05 | -6.55779E-06 | 0 |
| 11 | -8.27349 | 5.75821E-05 | 8.99935E-05 | -1.56248E-05 | 5.71005E-07 |
| 15 | -2.51515 | 1.11192E-03 | -1.30108E-04 | 6.01649E-06 | -1.0344E-07 |
| 16 | -0.29582 | 1.56741E-03 | -1.75935E-04 | 7.48039E-06 | -1.19345E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 15.78 | mm | 0.0631 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 47.85 | mm | 0.191 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.

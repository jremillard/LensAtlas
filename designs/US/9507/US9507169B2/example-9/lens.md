# Zoom lens, 15 elements, 72.1 to 203.58 mm, f/4.12

- lens: US9507169B2/example-9
- source: US9507169B2
- example: Example 9, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 203.58
- f_number: 4.12
- half_field_deg: 10.87 to 3.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 15
elements and 4 aspheric surfaces. The focal length is 72.1 to 203.58 mm at f/4.12, with a half field
of 10.87 to 3.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.12 | 10.87 | 1.5 | 22.338 | 17.948 | 12.22 |
| 2 | 120.03 | 4.12 | 6.4 | 47.492 | 16.29 | 12.089 | 18.078 |
| 3 | 203.58 | 4.12 | 3.74 | 77.338 | 1.5 | 2.498 | 27.669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.721 | 3.461 | 1.7433 / 49.22 | element 1 |
| 2 | -1601.2 | 0.2 | air |  |
| 3 | 131.511 | 1.5 | 1.6477 / 33.84 | element 2 |
| 4 | 55.998 | 6.453 | 1.497 / 81.61 | element 3 |
| 5 | 985.677 | d5 | air |  |
| 6 | 167.987 | 1 | 1.9108 / 35.25 | element 4 |
| 7 | 17.351 | 4.043 | 1.9212 / 23.96 | element 5 |
| 8 | 56.995 | 1.875 | air |  |
| 9 | -67.89 | 1 | 1.9108 / 35.25 | element 6 |
| 10 | 2048.78 | d10 | air |  |
| 11 | 36.71 | 3.312 | 1.8061 / 33.27 | element 7 |
| 12 | 927.577 | 3.317 | air |  |
| 13 | infinity | 2.258 | air | stop |
| 14 | 28.916 | 4.607 | 1.497 / 81.61 | element 8 |
| 15 | -49.194 | 1 | 1.9037 / 31.31 | element 9 |
| 16 | 34.308 | 2.09 | air |  |
| 17 | 35.491 | 4.271 | 1.4971 / 81.56 | element 10, asphere |
| 18 | -39.801 | d18 | air | asphere |
| 19 | 6078.59 | 1 | 1.4971 / 81.56 | element 11, asphere |
| 20 | 36.992 | d20 | air | asphere |
| 21 | -148.25 | 3.118 | 1.5481 / 45.82 | element 12 |
| 22 | -24.206 | 5.641 | air |  |
| 23 | -19.741 | 1.2 | 1.9537 / 32.32 | element 13 |
| 24 | -38.602 | 3.73 | air |  |
| 25 | -17.269 | 1.5 | 1.4875 / 70.44 | element 14 |
| 26 | 170.496 | 3.92 | 1.8467 / 23.78 | element 15 |
| 27 | -36.962 | 12.5 | air |  |
| 28 | infinity | 2 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -8.2062E-06 | -2.7516E-08 | 1.5458E-10 | 2.765E-13 |
| 18 | 0 | 4.5179E-06 | -3.2091E-08 | 1.7045E-10 | 1.6525E-13 |
| 19 | 0 | -1.1842E-06 | 3.2272E-08 | 1.6678E-11 | -2.0119E-12 |
| 20 | 0 | -3.6053E-06 | 2.6782E-08 | 1.7304E-10 | -3.1306E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 120.03 | mm | 0.48 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 203.58 | mm | 0.814 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.

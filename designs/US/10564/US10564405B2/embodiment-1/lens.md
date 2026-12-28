# Wide-angle lens, 7 elements, 1.19 mm, f/1.97

- lens: US10564405B2/embodiment-1
- source: US10564405B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.19
- f_number: 1.97
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Super wide-angle optical
system". It has 7 elements and 6 aspheric surfaces. The focal length is 1.19 mm at f/1.97, with a
half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.716 | 0.8 | 1.835 / 42.72 | element 1 |
| 2 | 3.89 | 1.66 | air |  |
| 3 | 50 | 0.6 | 1.74 / 59.1 | element 2, asphere |
| 4 | 2.7 | 2.39 | air | asphere |
| 5 | -4.1 | 1.6 | 1.804 / 46.5 | element 3 |
| 6 | -7.476 | 0.29 | air |  |
| 7 | 3.721 | 1.27 | 1.805 / 40.9 | element 4, asphere |
| 8 | -9.715 | 0.76 | air | asphere |
| 9 | infinity | 0.7 | air | stop in the patent, stop |
| 10 | 4.631 | 0.95 | 1.773 / 49.62 | element 5 |
| 11 | -2.6 | 0.3 | 1.923 / 20.88 | element 6 |
| 12 | 3.875 | 0.15 | air |  |
| 13 | 3.919 | 1.08 | 1.74 / 59.1 | element 7, asphere |
| 14 | -5.307 | 0.62 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.737195E-02 | -1.990643E-03 | 9.325857E-05 | -1.579806E-06 |
| 4 | -1 | 2.519815E-02 | 5.374012E-03 | -1.35876E-03 | 6.76766E-05 |
| 7 | 0 | 5.240657E-04 | -7.662172E-05 | -1.92098E-05 | 0 |
| 8 | 0 | 6.900172E-03 | -9.121338E-04 | 9.508714E-05 | 0 |
| 13 | 0 | -1.14327E-02 | 3.426939E-03 | -3.52636E-04 | 0 |
| 14 | 0 | 6.725823E-03 | 1.116064E-03 | 1.937055E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.19 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.

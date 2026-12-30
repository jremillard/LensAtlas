# Zoom lens, 11 elements, 4.735 to 56.934 mm, f/2.816 to 2.818

- lens: US6999241B2/example-4
- source: US6999241B2
- example: Example 4, 0 table 10 and the next two tables in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.735 to 56.934
- f_number: 2.816 to 2.818
- half_field_deg: 32.515 to 2.767
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and video camera
and digital still camera using the zoom lens". It has 11 elements and 5 aspheric surfaces. The focal
length is 4.735 to 56.934 mm at f/2.816 to 2.818, with a half field of 32.515 to 2.767 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.735 | 2.816 | 32.515 | 1 | 21.5 | 7.2 | 1 | 3.172858 |
| 2 | 22.932 | 2.711 | 6.945 | 16.547 | 5.953 | 3.314 | 4.869 | 3.186273 |
| 3 | 56.934 | 2.818 | 2.767 | 21.06 | 1.44 | 7.298 | 0.902 | 3.213348 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.855 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 27.412 | 6.55 | 1.60311 / 60.7 | element 2 |
| 3 | -149.171 | 0.15 | air |  |
| 4 | 22.681 | 3.95 | 1.7725 / 49.6 | element 3 |
| 5 | 57.358 | d5 | air |  |
| 6 | 57.358 | 0.7 | 1.834 / 37.2 | element 4 |
| 7 | 6.027 | 2.75 | air |  |
| 8 | -11.431 | 1 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 24.993 | 0.55 | air |  |
| 10 | 15.528 | 2.2 | 1.80518 / 25.4 | element 6 |
| 11 | -15.528 | 0.7 | 1.6968 / 55.6 | element 7 |
| 12 | 97.011 | d12 | air |  |
| 13 | infinity | 2.1 | air | stop |
| 14 | 10.701 | 2.7 | 1.5145 / 63.1 | element 8, asphere |
| 15 | -15.856 | 3.4 | air | asphere |
| 16 | 8.53 | 2.3 | 1.48749 / 70.4 | element 9 |
| 17 | -700 | 0.7 | 1.84666 / 23.9 | element 10 |
| 18 | 7.086 | d18 | air |  |
| 19 | 9.433 | 2.5 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -51.188 | d20 | air | asphere |
| 21 | infinity | 2.7 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.290787 | 7.42659E-05 | -9.45583E-06 | 4.14403E-07 | -1.09933E-08 |
| 14 | -1.39931 | -1.76234E-04 | 5.34872E-07 | -5.48708E-07 | 8.9457E-09 |
| 15 | -0.966288 | -1.0719E-04 | -1.16524E-06 | -4.24862E-07 | 4.56042E-09 |
| 19 | -0.530841 | 2.18369E-05 | 4.25755E-06 | -1.82715E-07 | 1.22783E-09 |
| 20 | -45.3023 | 5.43407E-05 | 4.79802E-06 | -2.64861E-07 | 1.26562E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 22.932 | mm | 0.0917 | printed | Example 4, 0 table 10 and the next two tables in text.md |
| f_3 | focal length | position 3 | 56.934 | mm | 0.228 | printed | Example 4, 0 table 10 and the next two tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length at the wide-angle end is printed as 4.674; the table gives 4.735. It is left out
  as an expected value: the other two focal lengths and the constant image distance fit the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

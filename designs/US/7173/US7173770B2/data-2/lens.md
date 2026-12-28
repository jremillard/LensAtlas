# Zoom lens, 6 elements, 28.94 to 115.8 mm, f/6 to 13.4

- lens: US7173770B2/data-2
- source: US7173770B2
- example: Numerical Data 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.94 to 115.8
- f_number: 6 to 13.4
- half_field_deg: 37.5 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and imaging apparatus using the same".
It has 6 elements and 3 aspheric surfaces. The focal length is 28.94 to 115.8 mm at f/6 to 13.4,
with a half field of 37.5 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 28.94 | 6 | 37.5 | 1.82 | 2.65 | 12.76 | 8.446846 |
| 2 | 57.95 | 9.2 | 20.3 | 5.41 | 3.44 | 7.36 | 30.549744 |
| 3 | 115.8 | 13.4 | 10.5 | 12.77 | 4.22 | 3.68 | 65.235407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.426 | 1 | 1.6727 / 32.1 | element 1 |
| 2 | -36.743 | 0.2 | air |  |
| 3 | 24.426 | 2.46 | 1.48749 / 70.23 | element 2 |
| 4 | -30.5 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -10.486 | 1 | 1.741 / 52.64 | element 3 |
| 7 | -104.115 | 0.2 | air |  |
| 8 | 42.619 | 3 | 1.51742 / 52.43 | element 4 |
| 9 | -17.557 | 0.2 | air |  |
| 10 | 127.054 | 3.35 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -12.398 | d11 | air | asphere |
| 12 | -13.042 | 1.5 | 1.7432 / 49.34 | element 6, asphere |
| 13 | 177.614 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.2952E-05 | 4.9641E-07 | 3.3577E-08 | 9.34E-11 |
| 11 | 0 | 8.96E-05 | 1.7434E-06 | -2.0088E-08 | 9.1843E-10 |
| 12 | 0 | 7.8974E-05 | 3.6755E-07 | -2.2277E-09 | 1.9965E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.94 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.5 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 57.95 | mm | 0.232 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.3 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 115.8 | mm | 0.463 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.5 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- Surface 11 A6 is printed as 1.7434 x 10^-5, a misprint: 1.7434 x 10^-6 is used.

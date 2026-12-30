# Zoom lens, 13 elements, 28.84 to 72.78 mm, f/4.12

- lens: US9086562B2/example-1
- source: US9086562B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.78
- f_number: 4.12
- half_field_deg: 37.64 to 15.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 13
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.78 mm at f/4.12, with a half field
of 37.64 to 15.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d12 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 37.64 | 1 | 14.778 | 4.5 | 7.798 | 27.189 |
| 2 | 45.5 | 4.12 | 24.68 | 13.119 | 6.57 | 4.457 | 7.84 | 34.139 |
| 3 | 72.78 | 4.12 | 15.88 | 22.424 | 1.5 | 2 | 10.298 | 48.504 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.713 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 31.963 | 10.992 | 1.59489 / 68.62 | element 2 |
| 3 | 169.433 | d3 | air |  |
| 4 | 82.966 | 0.1 | 1.54285 / 45 | element 3, asphere |
| 5 | 62.311 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 13.479 | 6.286 | air |  |
| 7 | -101.607 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 38.37 | 0.577 | air |  |
| 9 | 26.334 | 3.796 | 1.85505 / 23.78 | element 6 |
| 10 | -121.299 | 2.258 | air |  |
| 11 | -26.549 | 0.9 | 1.81081 / 40.73 | element 7, asphere |
| 12 | -47.78 | d12 | air |  |
| 13 | 173.731 | 2.414 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -38.54 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 17.775 | 2.901 | 1.59489 / 68.62 | element 9 |
| 17 | 32.958 | 2.898 | air |  |
| 18 | -72.257 | 0.8 | 1.91048 / 31.31 | element 10 |
| 19 | 20.272 | 3 | 1.56605 / 60.83 | element 11 |
| 20 | 188.332 | 2.812 | air |  |
| 21 | 30.819 | 5 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -22.823 | d22 | air | asphere |
| 23 | 4675.723 | 0.8 | 1.59412 / 67.02 | element 13 |
| 24 | 25.458 | d24 | air | asphere |
| 25 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.8837E-06 | -1.2798E-08 | 3.5641E-11 | -3.8705E-14 |
| 11 | 0 | 1.0076E-06 | 2.487E-09 | -1.2103E-11 | -1.913E-13 |
| 13 | 0 | -1.0731E-05 | -1.8028E-07 | 1.748E-09 | -3.9299E-12 |
| 14 | 0 | -7.9789E-06 | -1.524E-07 | 1.4243E-09 | -2.878E-12 |
| 21 | 0 | -2.202E-05 | -3.5095E-08 | 6.3239E-10 | -3.946E-12 |
| 22 | 0 | 2.5336E-05 | -1.0943E-07 | 9.7663E-10 | -4.5113E-12 |
| 24 | 0 | -8.3678E-06 | 6.5596E-08 | -1.6761E-10 | -5.3066E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 72.78 | mm | 0.291 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 10 of the 11 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.

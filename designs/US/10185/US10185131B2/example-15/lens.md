# Zoom lens, 9 elements, 10.4 to 19.97 mm, f/3.63 to 5.78

- lens: US10185131B2/example-15
- source: US10185131B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.4 to 19.97
- f_number: 3.63 to 5.78
- half_field_deg: 51.28 to 29.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 10.4 to
19.97 mm at f/3.63 to 5.78, with a half field of 51.28 to 29.07 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.4 | 3.63 | 51.28 | 15.97 | 6.1 | 5 |
| 2 | 14.41 | 4.6 | 38.695 | 8.78 | 6.11 | 7.98 |
| 3 | 19.97 | 5.78 | 29.07 | 4.11 | 5.57 | 13.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.611 | 0.5 | 1.94595 / 17.98 | element 1 |
| 2 | 11.574 | 4.83 | air |  |
| 3 | 189.552 | 0.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 10.901 | 1.82 | air | asphere |
| 5 | 14.723 | 4 | 1.94595 / 17.98 | element 3 |
| 6 | 71.447 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 7.944 | 2.35 | 1.497 / 81.61 | element 4, asphere |
| 9 | 117.82 | 2.18 | air | asphere |
| 10 | 12.682 | 1.8 | 1.497 / 81.61 | element 5 |
| 11 | 55.197 | 0.5 | 2.00069 / 25.46 | element 6 |
| 12 | 13.136 | 1 | air |  |
| 13 | 24.004 | 3.14 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -7.794 | 0.5 | 1.8061 / 40.92 | element 8 |
| 15 | -14.875 | d15 | air |  |
| 16 | -8.2 | 0.5 | 1.497 / 81.61 | element 9 |
| 17 | -28.497 | d17 | air | asphere |
| 18 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.44621E-06 | -1.89593E-07 | 1.96871E-09 | 0 |
| 4 | 0 | -4.39405E-05 | -6.05933E-07 | 0 | 0 |
| 8 | 0 | -5.08335E-05 | 4.14805E-07 | 0 | 0 |
| 9 | 0 | 1.45376E-04 | 8.8636E-07 | 0 | 0 |
| 13 | 0 | -1.78063E-04 | -6.27491E-06 | 1.47009E-07 | -1.15453E-08 |
| 17 | 0 | 1.3508E-04 | -1.07155E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 51.28 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 14.41 | mm | 0.0576 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 19.97 | mm | 0.0799 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

# Zoom lens, 17 elements, 10.77 to 18 mm, f/2.56 to 2.83

- lens: US11194138B2/example-2
- source: US11194138B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.77 to 18
- f_number: 2.56 to 2.83
- half_field_deg: 87.01 to 48.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 17 elements and 2 aspheric surfaces. The focal length is 10.77 to 18 mm at
f/2.56 to 2.83, with a half field of 87.01 to 48.57 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d14 | d22 | d30 |
|---|---|---|---|---|---|---|
| 1 | 10.77 | 2.56 | 87.01 | 77.78 | 7.25 | 37.99 |
| 2 | 18 | 2.83 | 48.57 | 20.7 | 11.21 | 54.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.398 | 3.5 | 2.001 / 29.1 | element 1 |
| 2 | 33.121 | 26.5 | air |  |
| 3 | -362.128 | 2.1 | 1.43875 / 94.9 | element 2 |
| 4 | 62.134 | 12.98 | air |  |
| 5 | -63.115 | 2 | 1.497 / 81.5 | element 3 |
| 6 | 88.525 | 15.24 | 1.65412 / 39.7 | element 4 |
| 7 | -54.312 | 3.6 | air |  |
| 8 | -40.632 | 2.2 | 1.43875 / 94.9 | element 5 |
| 9 | 83.071 | 3.01 | air |  |
| 10 | 124.966 | 15.23 | 1.51823 / 58.9 | element 6, asphere |
| 11 | -45.291 | 2.91 | air |  |
| 12 | -51.763 | 1.8 | 1.497 / 81.5 | element 7 |
| 13 | 90.976 | 6.35 | 1.53172 / 48.8 | element 8 |
| 14 | 3413.946 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 32.361 | 7.81 | 1.6779 / 55.3 | element 9 |
| 17 | -2327.857 | 1.54 | air |  |
| 18 | -104.285 | 1.75 | 1.92286 / 18.9 | element 10 |
| 19 | 43.418 | 6.02 | 1.92286 / 18.9 | element 11 |
| 20 | -104.665 | 5.85 | air |  |
| 21 | 138.822 | 2.06 | 1.883 / 40.8 | element 12 |
| 22 | 49.985 | d22 | air | asphere |
| 23 | 197.152 | 1.4 | 2.001 / 29.1 | element 13 |
| 24 | 61.397 | 7.96 | 1.43875 / 94.7 | element 14 |
| 25 | -51.412 | 0.8 | air |  |
| 26 | 62.041 | 11.01 | 1.43875 / 94.7 | element 15 |
| 27 | -23.264 | 1.8 | 1.804 / 46.6 | element 16 |
| 28 | 237.457 | 3.58 | air |  |
| 29 | 894.661 | 10.8 | 1.59349 / 67 | element 17 |
| 30 | -30.773 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 4.5774E-07 | 1.38703E-10 | -3.92146E-13 | 2.01577E-16 | -1.03983E-19 |
| 22 | 0 | 7.01849E-06 | 1.46613E-08 | -6.99691E-11 | 4.55025E-13 | -8.2268E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.77 | mm | 0.0431 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.99 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 87.01 deg, position 1 | 14.82 | mm | 0.296 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.59 | mm | 0.218 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 48.57 deg, position 2 | 14.82 | mm | 0.296 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.

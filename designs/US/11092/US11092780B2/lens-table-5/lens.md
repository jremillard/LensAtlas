# Camera lens, 15 elements, 93 mm, f/1.3

- lens: US11092780B2/lens-table-5
- source: US11092780B2
- example: Lens table 5, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 93
- f_number: 1.3
- half_field_deg: 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 15 elements and one aspheric surface. The focal length
is 93 mm at f/1.3, with a half field of 13.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.769 | 5.74 | 1.90043 / 37.4 | element 1 |
| 2 | 280 | 0.4 | air |  |
| 3 | 129.732 | 10.61 | 1.43875 / 94.7 | element 2 |
| 4 | -251.899 | 2.8 | 1.65412 / 39.7 | element 3 |
| 5 | 97.964 | 21.14 | air |  |
| 6 | 55.085 | 8.25 | 1.59522 / 67.7 | element 4 |
| 7 | 149.675 | 0.4 | air |  |
| 8 | 46.556 | 10.36 | 1.59522 / 67.7 | element 5 |
| 9 | 253.783 | 7.2 | air |  |
| 10 | 163.651 | 2 | 1.72047 / 34.7 | element 6, asphere |
| 11 | 30.087 | 11.02 | air |  |
| 12 | infinity | 4.18 | air | stop |
| 13 | -127.698 | 1.49 | 1.6727 / 32.1 | element 7 |
| 14 | 48.792 | 1 | 1.60401 / 29.8 | element 8 |
| 15 | 63.573 | 7.43 | 1.883 / 40.8 | element 9 |
| 16 | -509.809 | 1.89 | air |  |
| 17 | -235.047 | 1.58 | 1.61293 / 37 | element 10 |
| 18 | 59.972 | 8.5 | 1.91082 / 35.3 | element 11 |
| 19 | -149.349 | 4.06 | air |  |
| 20 | 86.166 | 8.5 | 1.883 / 40.8 | element 12 |
| 21 | -44.007 | 1.67 | 1.64769 / 33.8 | element 13 |
| 22 | 70.813 | 6.76 | air |  |
| 23 | -44.658 | 1.8 | 1.59551 / 39.2 | element 14 |
| 24 | -1491.939 | 0.5 | air |  |
| 25 | 142.767 | 3.8 | 1.90043 / 37.4 | element 15 |
| 26 | -241.815 | 11.94 | air |  |
| 27 | infinity | 2.3 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.42661E-06 | 3.60279E-10 | -3.34599E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 93 | mm | 0.372 | printed | lens table of Lens table 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.45 | mm | 0.0578 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 19 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

# Zoom lens, 18 elements, 10.5 to 136.46 mm, f/2.87 to 4.6

- lens: US10197780B2/lens-table-3
- source: US10197780B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 136.46
- f_number: 2.87 to 4.6
- half_field_deg: 35.4 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 10.5 to 136.46
mm at f/2.87 to 4.6, with a half field of 35.4 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.5 | 2.87 | 35.4 | 1.23 | 2.37 | 34.45 | 9.61 | 5.52 | 14.57 |
| 2 | 46.28 | 4.1 | 8.92 | 23.6 | 0.8 | 13.66 | 3.05 | 15.91 | 10.75 |
| 3 | 136.46 | 4.6 | 3.05 | 33.19 | 3.59 | 1.28 | 1.59 | 13.6 | 14.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.393 | 1.73 | 1.9165 / 31.6 | element 1 |
| 2 | 41.368 | 7.67 | 1.43875 / 94.9 | element 2 |
| 3 | -395.541 | 0.15 | air |  |
| 4 | 71.513 | 3.2 | 1.43875 / 94.9 | element 3 |
| 5 | 463.188 | 0.13 | air |  |
| 6 | 43.012 | 4.95 | 1.76385 / 48.5 | element 4 |
| 7 | 1399.112 | d7 | air |  |
| 8 | -123.122 | 0.86 | 1.755 / 52.3 | element 5 |
| 9 | 25.247 | d9 | air |  |
| 10 | -48.716 | 0.95 | 2.001 / 29.1 | element 6, asphere |
| 11 | 17.846 | 3.24 | air | asphere |
| 12 | -22.718 | 0.8 | 1.43875 / 94.9 | element 7 |
| 13 | 77.024 | 1.28 | air |  |
| 14 | 59.449 | 2.38 | 1.92286 / 18.9 | element 8 |
| 15 | -45.673 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 17.355 | 4.47 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -252.397 | 4.15 | air | asphere |
| 19 | 7766.941 | 0.7 | 1.834 / 37.2 | element 10 |
| 20 | 19.536 | 0.44 | air |  |
| 21 | 26.557 | 3.38 | 1.43875 / 94.9 | element 11 |
| 22 | -29.192 | 0.8 | air |  |
| 23 | 20.147 | 0.58 | 1.95375 / 32.3 | element 12 |
| 24 | 14.447 | 3.52 | 1.48749 / 70.2 | element 13 |
| 25 | -91.245 | d25 | air |  |
| 26 | -123.808 | 2.51 | 1.84666 / 23.8 | element 14 |
| 27 | -13.574 | 0.58 | 1.7859 / 44.2 | element 15 |
| 28 | 23.406 | d28 | air |  |
| 29 | 32.598 | 5.9 | 1.48749 / 70.2 | element 16 |
| 30 | -15.682 | 0.77 | 2.00069 / 25.5 | element 17 |
| 31 | -49.686 | 0.17 | air |  |
| 32 | 38.063 | 4.46 | 1.48749 / 70.2 | element 18 |
| 33 | -27.437 | 10.16 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 3.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.79074E-05 | -2.25311E-07 | 2.23331E-09 |
| 11 | 0 | -1.85202E-05 | -2.9724E-07 | 3.55529E-09 |
| 17 | 0 | -9.85475E-06 | -3.15564E-08 | 7.7726E-11 |
| 18 | 0 | 1.69516E-05 | -3.61467E-08 | 1.94911E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | lens table of Lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.43 | mm | 0.0617 | printed | lens table of Lens table 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.4 deg, position 1 | 6.45 | mm | 0.129 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 46.28 | mm | 0.185 | printed | lens table of Lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.43 | mm | 0.0617 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 136.46 | mm | 0.546 | printed | lens table of Lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.43 | mm | 0.0682 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

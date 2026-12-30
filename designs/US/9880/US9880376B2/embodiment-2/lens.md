# Zoom lens, 13 elements, 9.47 to 90.54 mm, f/2.88 to 5.77

- lens: US9880376B2/embodiment-2
- source: US9880376B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.47 to 90.54
- f_number: 2.88 to 5.77
- half_field_deg: 40.5 to 4.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 9.47 to 90.54
mm at f/2.88 to 5.77, with a half field of 40.5 to 4.94 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.47 | 2.88 | 40.5 | 0.88 | 19.84 | 4.48 | 3.71 |
| 2 | 36.56 | 4.86 | 12.2 | 19.91 | 5.65 | 10.71 | 13.87 |
| 3 | 90.54 | 5.77 | 4.94 | 33.41 | 0.35 | 11.23 | 20.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.406 | 1.38 | 1.90366 / 31.3 | element 1 |
| 2 | 34.849 | 4.71 | 1.497 / 81.5 | element 2 |
| 3 | 337.524 | 0.17 | air |  |
| 4 | 38.962 | 3.96 | 1.59522 / 67.7 | element 3 |
| 5 | 347.617 | d5 | air |  |
| 6 | 25449.906 | 0.79 | 1.83481 / 42.7 | element 4 |
| 7 | 9.857 | 4.7 | air |  |
| 8 | -25.748 | 0.6 | 1.59522 / 67.7 | element 5 |
| 9 | 27.61 | 0.17 | air |  |
| 10 | 18.412 | 1.8 | 1.95906 / 17.5 | element 6 |
| 11 | 52.779 | d11 | air |  |
| 12 | 13.033 | 1.96 | 1.76802 / 49.2 | element 7, asphere |
| 13 | -602.983 | 0.42 | air | asphere |
| 14 | 8.828 | 2.16 | 1.497 / 81.5 | element 8 |
| 15 | 39.399 | 0.72 | 1.69895 / 30.1 | element 9 |
| 16 | 7.024 | 3.38 | air |  |
| 17 | infinity | 5.44 | air | stop |
| 18 | 19.947 | 2.55 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -14.028 | 0.17 | air |  |
| 20 | -13.916 | 0.6 | 2.001 / 29.1 | element 11 |
| 21 | -24.185 | d21 | air |  |
| 22 | -25.187 | 0.61 | 1.497 / 81.5 | element 12 |
| 23 | 153.49 | d23 | air |  |
| 24 | 16.153 | 3.56 | 1.497 / 81.5 | element 13 |
| 25 | 127.84 | 2.6 | air |  |
| 26 | infinity | 2.93 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 12 | -0.850368 | 1.36385E-05 |
| 13 | -10038.2 | 4.51561E-06 |
| 18 | -3.72187 | 4.33347E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.47 | mm | 0.0379 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.53 | mm | 0.0221 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.5 deg, position 1 | 6.72 | mm | 0.134 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 36.56 | mm | 0.146 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.53 | mm | 0.0221 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 90.54 | mm | 0.362 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.53 | mm | 0.0453 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

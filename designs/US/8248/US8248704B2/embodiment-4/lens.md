# Zoom lens, 14 elements, 1 to 14.18 mm, f/2.02 to 2.74

- lens: US8248704B2/embodiment-4
- source: US8248704B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 14.18
- f_number: 2.02 to 2.74
- half_field_deg: 32.29 to 2.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 14.18 mm
at f/2.02 to 2.74, with a half field of 32.29 to 2.55 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.02 | 32.29 | 0.55 | 17.81 | 1.59 | 5.68 |
| 2 | 14.18 | 2.74 | 2.55 | 13.82 | 4.54 | 5.61 | 1.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.393 | 0.58 | 1.84666 / 23.8 | element 1 |
| 2 | 12.412 | 2.07 | 1.497 / 81.5 | element 2 |
| 3 | -206.579 | 0.08 | air |  |
| 4 | 12.368 | 1.32 | 1.834 / 37.2 | element 3 |
| 5 | 33.551 | d5 | air |  |
| 6 | 9.736 | 0.27 | 1.883 / 40.8 | element 4 |
| 7 | 1.609 | 0.8 | air |  |
| 8 | -4.555 | 0.27 | 1.883 / 40.8 | element 5 |
| 9 | 6.486 | 0.08 | air |  |
| 10 | 3.966 | 1.02 | 1.94595 / 18 | element 6 |
| 11 | 55.395 | d11 | air |  |
| 12 | infinity | 0.24 | air | stop |
| 13 | 8.135 | 1.48 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -7.93 | 0.09 | air | asphere |
| 15 | 229.353 | 1.28 | 1.56384 / 60.7 | element 8 |
| 16 | -3.943 | 0.27 | 1.92286 / 18.9 | element 9 |
| 17 | -5.701 | d17 | air |  |
| 18 | -4.33 | 0.94 | 1.6668 / 33 | element 10 |
| 19 | -2.151 | 0.38 | 1.58313 / 59.4 | element 11 |
| 20 | 6.521 | d20 | air | asphere |
| 21 | 16.616 | 0.54 | 1.48749 / 70.2 | element 12 |
| 22 | -14.713 | 0.08 | air |  |
| 23 | 4.594 | 0.33 | 1.84666 / 23.8 | element 13 |
| 24 | 2.564 | 0.2 | air |  |
| 25 | 3.604 | 0.73 | 1.6968 / 55.5 | element 14 |
| 26 | -8.493 | 1.1 | air |  |
| 27 | infinity | 1.04 | 1.51633 / 64.2 |  |
| 28 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.449444 | -1.30577E-03 | 1.44949E-04 | -4.97456E-06 | -1.43589E-09 |
| 14 | -1.90395 | 2.48662E-04 | 1.52388E-04 | -5.95791E-06 | 0 |
| 20 | -38.6255 | 1.30237E-02 | -5.04705E-03 | 9.41838E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 14.18 | mm | 0.0567 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 13 elements, 4.2 to 11.16 mm, f/1.8 to 2.4

- lens: US9964743B2/embodiment-2
- source: US9964743B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.2 to 11.16
- f_number: 1.8 to 2.4
- half_field_deg: 35.54 to 17.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4.2 to 11.16 mm
at f/1.8 to 2.4, with a half field of 35.54 to 17.77 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 1.8 | 35.54 | 0.61 | 25.84 | 8.14 | 8.36 | 8.12 |
| 2 | 36.48 | 3 | 35.54 | 19.85 | 6.61 | 3.85 | 3.65 | 17.12 |
| 3 | 168 | 5.2 | 35.54 | 24.66 | 1.8 | 1 | 21.58 | 2.05 |
| 4 | 11.16 | 2.4 | 17.77 | 11.43 | 15.02 | 4.05 | 7.21 | 13.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.176 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 36.685 | 6.31 | 1.497 / 81.5 | element 2 |
| 3 | 5194.038 | 0.15 | air |  |
| 4 | 34.537 | 4.16 | 1.497 / 81.5 | element 3 |
| 5 | 145.241 | 0.1 | air |  |
| 6 | 27.522 | 3.67 | 1.59522 / 67.7 | element 4 |
| 7 | 58.129 | d7 | air |  |
| 8 | 56.214 | 0.45 | 2.04976 / 27.1 | element 5 |
| 9 | 6.182 | 3.19 | air |  |
| 10 | -23.467 | 0.4 | 2.001 / 29.1 | element 6 |
| 11 | 38.775 | 0.12 | air |  |
| 12 | 13.144 | 3.45 | 1.95906 / 17.5 | element 7 |
| 13 | -10.636 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 51.426 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 12.067 | 3.6 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -206.102 | 4.14 | air |  |
| 18 | 36.248 | 0.6 | 2.001 / 29.1 | element 10 |
| 19 | 9.129 | 0.77 | air |  |
| 20 | 10.27 | 2.48 | 1.4971 / 81.6 | element 11, asphere |
| 21 | 141.614 | d21 | air |  |
| 22 | 14.775 | 2.96 | 1.4971 / 81.6 | element 12, asphere |
| 23 | -19.624 | 0.5 | 1.94595 / 18 | element 13 |
| 24 | -22.712 | d24 | air |  |
| 25 | infinity | 1.44 | 1.515 / 70 |  |
| 26 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | -1.94831 | 9.03636E-05 | -1.63379E-07 |
| 20 | 0.42017 | -1.153E-04 | -7.75317E-07 |
| 22 | -1.44647 | -6.01637E-07 | -2.42151E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.87 | mm | 0.0515 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 36.48 | mm | 0.146 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.87 | mm | 0.0875 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 168 | mm | 0.672 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.8 | mm | 0.084 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 11.16 | mm | 0.0446 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 18.11 | mm | 0.0724 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

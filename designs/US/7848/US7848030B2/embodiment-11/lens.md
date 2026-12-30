# Zoom lens, 9 elements, 5.963 to 17.92 mm, f/2.83 to 3.72

- lens: US7848030B2/embodiment-11
- source: US7848030B2
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.963 to 17.92
- f_number: 2.83 to 3.72
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using image forming optical system". It has 9 elements and 4 aspheric
surfaces. The focal length is 5.963 to 17.92 mm at f/2.83 to 3.72. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d10 | d11 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.963 | 2.83 | not given | 12.07 | 1.65 | 1.43 | 5.7 | 4.24 | 1.34 |
| 2 | 13.628 | 3.38 | not given | 3.24 | 10.49 | 2.38 | 6.73 | 2.26 | 1.24 |
| 3 | 17.92 | 3.72 | not given | 0.8 | 12.92 | 7.19 | 2.99 | 1.19 | 1.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.87 | 1.1 | 1.72916 / 54.68 | element 1 |
| 2 | 10.163 | 3.4 | air |  |
| 3 | infinity | 12.5 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 65.968 | 2.2 | 1.8061 / 40.92 | element 2, asphere |
| 6 | 34.34 | 0.7 | 1.497 / 81.54 | element 3 |
| 7 | 16.507 | d7 | air |  |
| 8 | 12.709 | 3.5 | 1.691 / 54.82 | element 4, asphere |
| 9 | -12 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | -19.22 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -11.798 | 0.7 | 1.51823 / 58.9 | element 6 |
| 13 | 9.026 | 1.6 | 1.816 / 46.62 | element 7 |
| 14 | 28.27 | d14 | air |  |
| 15 | 17.528 | 3.5 | 1.43875 / 94.93 | element 8, asphere |
| 16 | -6.2 | 0.35 | 1.42001 / 6.55 | element 9 |
| 17 | -7.105 | d17 | air | asphere |
| 18 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 2.33447E-05 | 9.26176E-07 |
| 8 | 0 | -9.4123E-05 | -8.5174E-07 |
| 15 | 0 | -1.8705E-04 | -7.75271E-05 |
| 17 | 0 | 6.13858E-04 | -4.72544E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.963 | mm | 0.0239 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 13.628 | mm | 0.0545 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 17.92 | mm | 0.0717 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe number 6.55 of the thin layer behind surface 16 is as printed.

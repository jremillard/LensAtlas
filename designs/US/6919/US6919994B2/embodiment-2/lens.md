# Zoom lens, 7 elements, 8 to 22.01 mm, f/2.9 to 5.08

- lens: US6919994B2/embodiment-2
- source: US6919994B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8 to 22.01
- f_number: 2.9 to 5.08
- half_field_deg: 32.05 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens including at least four aspheric
surfaces". It has 7 elements and 6 aspheric surfaces. The focal length is 8 to 22.01 mm at f/2.9 to
5.08, with a half field of 32.05 to 12.35 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 8 | 2.9 | 32.05 | 17.24 | 8.35 | 1.024196 |
| 2 | 22.01 | 5.08 | 12.35 | 2.54 | 22.53 | 1.056154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.385 | 1.2 | 1.78799 / 47.5 | element 1, asphere |
| 2 | 6.628 | 3.69 | air | asphere |
| 3 | 12.656 | 1.92 | 1.80517 / 25.4 | element 2 |
| 4 | 27.326 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.558 | 2.46 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -114.37 | 0.48 | air | asphere |
| 8 | -441.38 | 1.63 | 1.72 / 50.3 | element 4 |
| 9 | -14.892 | 0.55 | 1.84665 / 23.9 | element 5 |
| 10 | 44.943 | 0.56 | air |  |
| 11 | 999.779 | 1 | 1.72249 / 29.2 | element 6, asphere |
| 12 | 21.416 | d12 | air | asphere |
| 13 | 312.978 | 1.93 | 1.48749 / 70.4 | element 7 |
| 14 | -21.584 | 3.52 | air |  |
| 15 | infinity | 1.08 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.27226E-04 | -4.24279E-06 | 6.91615E-08 | -4.5901E-10 |
| 2 | -2.97652 | 1.16035E-03 | -1.98461E-05 | 2.9216E-07 | -1.8758E-09 |
| 6 | -2.05687 | 9.12632E-04 | 1.28449E-06 | 1.76127E-07 | -6.06308E-09 |
| 7 | 0 | 2.19604E-04 | -1.40534E-06 | -3.97562E-07 | -5.92886E-10 |
| 11 | -7.84182 | 1.91476E-03 | -8.33168E-05 | -2.79911E-06 | -1.41343E-08 |
| 12 | 3.04364 | 3.08541E-03 | -2.91028E-05 | -1.96259E-06 | -6.18603E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 22.01 | mm | 0.088 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

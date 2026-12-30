# Zoom lens, 7 elements, 7.21 to 20.56 mm, f/1.96 to 3.77

- lens: US7626768B2/embodiment-19
- source: US7626768B2
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.21 to 20.56
- f_number: 1.96 to 3.77
- half_field_deg: 33.05 to 12.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 6 aspheric surfaces. The focal length is 7.21 to 20.56 mm at f/1.96 to 3.77, with
a half field of 33.05 to 12.48 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.21 | 1.96 | 33.045 | 11.75 | 7.65 | 0.8 | 0.504707 |
| 2 | 12.17 | 2.64 | 20.54 | 5.24 | 8.88 | 3.67 | 0.509334 |
| 3 | 20.56 | 3.77 | 12.485 | 1.15 | 12.56 | 6.5 | 0.529914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.074 | 1.07 | 1.81474 / 37.03 | element 1, asphere |
| 2 | 7.196 | 3.33 | air | asphere |
| 3 | 10.8 | 1.41 | 1.9068 / 21.2 | element 2 |
| 4 | 25.164 | 1.44 | air |  |
| 5 | -10.203 | 0.6 | 1.72916 / 54.66 | element 3 |
| 6 | -135.833 | d6 | air |  |
| 7 | 6.502 | 2.59 | 1.63246 / 63.8 | element 4, asphere |
| 8 | -19.202 | 0.1 | air | asphere |
| 9 | 9.505 | 0.63 | 1.92286 / 20.88 | element 5 |
| 10 | 5.644 | 2.89 | air |  |
| 11 | -21.863 | 1.26 | 1.48749 / 70.45 | element 6 |
| 12 | -7.726 | d12 | air |  |
| 13 | -11.251 | 0.86 | 1.5247 / 56.24 | element 7, asphere |
| 14 | -20.216 | d14 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.59718E-04 | -3.11014E-05 | 8.29049E-07 | -1.09284E-08 | 6.5572E-11 |
| 2 | 0 | 8.46466E-04 | -2.84513E-05 | 1.03543E-07 | 2.12528E-08 | -3.12894E-10 |
| 7 | 0 | -4.40865E-04 | -2.10515E-06 | -5.98113E-09 | 8.78276E-11 | 0 |
| 8 | 0 | 5.53958E-04 | -4.43099E-06 | 1.66778E-07 | 0 | 0 |
| 13 | 0 | -1.80421E-03 | -1.84005E-04 | 2.14189E-05 | -6.75424E-07 | -1.04548E-08 |
| 14 | 0 | -1.88435E-03 | -1.08716E-04 | 1.36062E-05 | -4.81727E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.21 | mm | 0.0288 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 12.17 | mm | 0.0487 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 20.56 | mm | 0.0822 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.

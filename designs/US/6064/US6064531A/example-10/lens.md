# Zoom lens, 7 elements, 25.6 to 72.7 mm, f/4.63 to 11.51

- lens: US6064531A/example-10
- source: US6064531A
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.6 to 72.7
- f_number: 4.63 to 11.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 25.6 to 72.7 mm at f/4.63 to 11.51. The table gives 2
positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 25.6 | 4.63 | not given | 2.1 | 10.011 | 5.400271 |
| 2 | 72.7 | 11.51 | not given | 12.264 | 1 | 46.407154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.72 | 1.8 | 1.762 / 40.1 | element 1 |
| 2 | 19.45 | 1.768 | air |  |
| 3 | 59.523 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 23.164 | d4 | air |  |
| 5 | infinity | 0.75 | air | stop |
| 6 | -8.183 | 1.279 | 1.57501 / 41.5 | element 3 |
| 7 | -16.126 | 0.166 | air |  |
| 8 | 108.336 | 1.687 | 1.60311 / 60.7 | element 4 |
| 9 | -28.293 | 0.2 | air |  |
| 10 | 54.397 | 2.6 | 1.51633 / 64.14 | element 5 |
| 11 | -11.5 | d11 | air | asphere |
| 12 | -19.413 | 2.2 | 1.72151 / 29.23 | element 6 |
| 13 | -15.735 | 0.625 | air | asphere |
| 14 | -12.296 | 1.5 | 1.6968 / 56.47 | element 7 |
| 15 | 212.414 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.21945 | 2.07987E-04 | -3.80627E-06 | 1.80825E-07 | -3.20556E-09 |
| 13 | 1.12658 | -5.88716E-05 | 1.15526E-06 | -1.46559E-08 | 1.33748E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.6 | mm | 0.102 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.0216 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 72.7 | mm | 0.291 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.404 | mm | 0.186 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: r15 is printed as -212.414. With 212.414 both printed focal lengths and both
  printed back focal lengths fB follow.
- Misprint corrected: the conic constant of surface 13 is printed as -1.12658. With 1.12658 the spot
  on the axis at 72.7 mm shrinks from 16 to 1 micrometer.

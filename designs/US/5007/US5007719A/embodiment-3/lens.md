# Zoom lens, 6 elements, 18.425 to 28.41 mm, f/3.45 to 5.12

- lens: US5007719A/embodiment-3
- source: US5007719A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.425 to 28.41
- f_number: 3.45 to 5.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal imaging optical system having
moire eliminating function". It has 6 elements and 2 aspheric surfaces. The focal length is 18.425
to 28.41 mm at f/3.45 to 5.12. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.425 | 3.45 | not given | 4.892 | 1.425 | 4.068 | 4.199233 |
| 2 | 28.41 | 5.12 | not given | 3.792 | 6.093 | 0.5 | 5.100959 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 |  |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 |  |
| 5 | infinity | d5 | air |  |
| 6 | 10.7743 | 3.07 | 1.51633 / 64.15 | element 1, asphere |
| 7 | 20.1979 | d7 | air |  |
| 8 | infinity | 9.4002 | 1.54869 / 45.55 |  |
| 9 | infinity | 1.2 | air |  |
| 10 | -17.8926 | 0.8 | 1.883 / 40.78 | element 2 |
| 11 | 18.493 | d11 | air |  |
| 12 | infinity | 1.7972 | 1.72916 / 54.68 | element 3 |
| 13 | -26.5428 | 0.2 | air |  |
| 14 | 19.3551 | 2.5 | 1.72916 / 54.68 | element 4 |
| 15 | -36.2672 | 0.2 | air |  |
| 16 | 12.4338 | 2.9503 | 1.72916 / 54.68 | element 5 |
| 17 | infinity | 0.7016 | 1.84666 / 23.78 | element 6 |
| 18 | 18.4298 | 1.87 | air | asphere |
| 19 | infinity | 10.5 | 1.54869 / 45.55 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | 1.0722E-04 | -9.5978E-06 |
| 18 | 0 | 7.507E-05 | -5.0025E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.425 | mm | 0.0737 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 28.41 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 4.19923),
  `bf_2` (calculated 5.10096). The patent means something else, or the number was misread.

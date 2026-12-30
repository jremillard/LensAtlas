# Zoom lens, 7 elements, 3.6 to 12 mm, f/2

- lens: US5570234A/embodiment-2
- source: US5570234A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 12
- f_number: 2
- half_field_deg: 32 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact wide-angle variable focal length
lens system". It has 7 elements and 3 aspheric surfaces. The focal length is 3.6 to 12 mm at f/2,
with a half field of 32 to 10.5 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 2 | 32 | 0.8 | 10.7711 | 5.4821 | 1 | 0.9492585 |
| 2 | 6.6 | 2 | not given | 7.1339 | 4.4361 | 3.9886 | 2.4945 | 0.9492731 |
| 3 | 12 | 2 | 10.5 | 10.5637 | 1 | 1 | 5.4894 | 0.9493124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.828 | 1.8 | 1.48749 / 70.2 | element 1 |
| 2 | 83.6145 | d2 | air |  |
| 3 | 37.3469 | 1 | 1.7725 / 49.66 | element 2 |
| 4 | 3.8729 | 2.6 | air |  |
| 5 | 28.3615 | 1.3 | 1.80518 / 25.43 | element 3, asphere |
| 6 | -254.9822 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 8.9772 | 2.3 | 1.6691 / 55.4 | element 4, asphere |
| 9 | 3605.5407 | 0.15 | air |  |
| 10 | 8.7373 | 2.38 | 1.67 / 51.62 | element 5 |
| 11 | -19.6719 | 0.1 | air |  |
| 12 | 17.7501 | 0.7 | 1.80518 / 25.43 | element 6 |
| 13 | 3.8188 | 1.18 | air |  |
| 14 | 12.2245 | 2.2 | 1.6691 / 55.4 | element 7, asphere |
| 15 | -13.7931 | d15 | air |  |
| 16 | infinity | 2.9 | 1.51633 / 64.15 |  |
| 17 | infinity | 1.6 | 1.617 / 62.79 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.15 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.3801E-04 | 5.4288E-06 | 3.0505E-08 |
| 8 | 0 | -7.1878E-04 | -4.2828E-06 | -2.4556E-07 |
| 14 | 0 | 9.5034E-04 | -2.9226E-05 | 1.0814E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 6.44714). The
  printed focal length seems to be rounded, or a printed space is slightly off.
- Aperture: the patent prints f/2 once for all positions. At position 3 the outer rays of f/2 do not
  get through the table, so the lens is slower there.
- A8 of surface 5: the patent prints 3.0505e-06. With that number rays don't focus. With 3.0505e-08
  they do, at all positions, so the printed number is a misprint and 3.0505e-08 is used.

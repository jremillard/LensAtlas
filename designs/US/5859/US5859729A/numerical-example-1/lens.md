# Zoom lens, 9 elements, 28.9 to 77.18 mm, f/4.6 to 5.88

- lens: US5859729A/numerical-example-1
- source: US5859729A
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.18
- f_number: 4.6 to 5.88
- half_field_deg: 36.8 to 15.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a 35 mm single-lens reflex or compact camera, 28.9 to 77.18 mm. Four
groups: positive, negative, positive, positive. It needs only 9 lenses and one surface is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 4.6 | 36.8 | 2.11 | 15.24 | 2.5 | 39.16019 |
| 2 | 46.89 | not given | not given | 10.57 | 7.71 | 1.84 | 47.36407 |
| 3 | 77.18 | 5.88 | 15.65 | 20.5 | 1.5 | 1.33 | 54.11436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.94 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 25.51 | 0.22 | air |  |
| 3 | 26.03 | 7 | 1.69679 / 55.5 | element 2 |
| 4 | 127.3 | d4 | air |  |
| 5 | 89.22 | 1.1 | 1.71299 / 53.8 | element 3 |
| 6 | 10.93 | 4.7 | air |  |
| 7 | -107.83 | 1 | 1.71299 / 53.8 | element 4 |
| 8 | 22.92 | 0.12 | air |  |
| 9 | 16.59 | 3.05 | 1.76182 / 26.5 | element 5 |
| 10 | 93.07 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 15.64 | 2.85 | 1.66671 / 48.3 | element 6 |
| 13 | -23.93 | 0.03 | air |  |
| 14 | -24.07 | 1 | 1.80518 / 25.4 | element 7 |
| 15 | 65.66 | 5.43 | air |  |
| 16 | infinity | d16 | air | flare cutter |
| 17 | 20.57 | 3.55 | 1.6779 / 55.3 | element 8 |
| 18 | -29.37 | 0.12 | air | asphere |
| 19 | -54.19 | 1.2 | 1.71999 / 50.3 | element 9 |
| 20 | 25.73 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 18 | 0 | 9.156E-05 | 4.162E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 46.89 | mm | 0.188 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 77.18 | mm | 0.309 | printed | Numerical Example 1 in text.md |
| f1 | focal length of group 1 | d line | 72.74 | mm | 0.87 | printed | Table 8 (ratio to the shortest focal length) |
| f2 | focal length of group 2 | d line | -17.63 | mm | 0.21 | printed | Table 8 (ratio to the shortest focal length) |
| f3 | focal length of group 3 | d line | 37.83 | mm | 0.45 | printed | Table 8 (ratio to the shortest focal length) |
| f4 | focal length of group 4 | d line | 58.38 | mm | 0.7 | printed | Table 8 (ratio to the shortest focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space of the table of the patent (0.00 at the wide end) tells how far the fourth group
  has moved; the patent does not print the distance to the film. The paraxial image is used. It
  agrees with the movement to 0.05 mm at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

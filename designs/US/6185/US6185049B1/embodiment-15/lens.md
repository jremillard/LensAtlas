# Zoom lens, 5 elements, 22.7 to 89 mm, f/6 to 11.18

- lens: US6185049B1/embodiment-15
- source: US6185049B1
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 89
- f_number: 6 to 11.18
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 22.7 to 89 mm at f/6 to 11.18. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 22.7 | 6 | not given | 3.117 | 7.656 | 7.397303 |
| 2 | 51.62 | 8.4 | not given | 7.986 | 2.786 | 29.649618 |
| 3 | 89 | 11.18 | not given | 9.851 | 0.921 | 57.979755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65 | 1 | 1.84666 / 23.82 | element 1 |
| 2 | -296.009 | 0.35 | air |  |
| 3 | 9.523 | 2.3 | 1.48749 / 70.44 | element 2 |
| 4 | 23.559 | d4 | air |  |
| 5 | infinity | 1.05 | air | stop |
| 6 | infinity | 1 | 1.522 / 53 | element 3, asphere |
| 7 | 13.27 | 1.3 | air | asphere |
| 8 | -42.475 | 2.2 | 1.6779 / 55.52 | element 4 |
| 9 | -6.369 | d9 | air |  |
| 10 | -14.136 | 0.95 | 1.76683 / 49.47 | element 5, asphere |
| 11 | 38.445 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -3.0333905E-03 | -1.029978E-04 | 2.3497966E-05 | -3.1214829E-06 | 1.4925355E-07 | 0 | 0 |
| 7 | 0 | -1.6591999E-03 | -9.3675085E-05 | 2.6326282E-05 | -2.8668999E-06 | 1.242951E-07 | 0 | 0 |
| 10 | -21.1153 | -1.1386614E-03 | 3.3135709E-05 | -6.7211876E-07 | 1.2186154E-08 | -2.3028968E-10 | 3.0093585E-12 | -1.5889185E-14 |
| 11 | 0 | -3.8680196E-04 | 4.3958235E-06 | 1.7112179E-07 | -8.1088683E-09 | 1.4481787E-10 | 1.2505028E-12 | -4.3356942E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 51.62 | mm | 0.206 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 89 | mm | 0.356 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 7, A10. The table gives 2.8668999E-06, and this file uses
  -2.8668999E-06 (another sign). Of all changes of one number it makes the picture sharpest: the
  blur on the axis is more than 100 times smaller, and over the field about 13 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

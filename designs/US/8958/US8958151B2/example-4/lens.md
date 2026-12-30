# Eyepiece, 9 elements, 17.5 to 8.74 mm

- lens: US8958151B2/example-4
- source: US8958151B2
- example: Example 4, in text.md
- type: eyepiece
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 8.74
- f_number: not given
- half_field_deg: 32 to 40
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular zoom optical system and optical
instrument". It has 9 elements with spherical surfaces only. The focal length is 17.5 to 8.74 mm,
with a half field of 32 to 40 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d1 | d4 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | not given | 32 | 18.5 | 18.39 | 15.58 | -13.523267 |
| 2 | 12.4 | not given | not given | 15.2 | 10.69 | 26.56 | -16.806018 |
| 3 | 8.74 | not given | 40 | 15 | 0.83 | 38.9 | -19.287850 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | eye |
| 2 | -123.327 | 1.5 | 1.80518 / 25.4 | element 1 |
| 3 | 60 | 8.2 | 1.6935 / 53.2 | element 2 |
| 4 | -25 | d4 | air | conic |
| 5 | 119.051 | 4.5 | 1.72916 / 54.7 | element 3 |
| 6 | -150 | 0.2 | air |  |
| 7 | 90 | 1.8 | 1.80518 / 25.4 | element 4 |
| 8 | 31.5 | 10.8 | 1.72916 / 54.7 | element 5 |
| 9 | -180 | 0.2 | air |  |
| 10 | 40 | 5.5 | 1.6968 / 55.5 | element 6 |
| 11 | 180 | d11 | air |  |
| 12 | -93.795 | 1.3 | 1.5168 / 64.1 | element 7 |
| 13 | 35.308 | 4 | air |  |
| 14 | -32.884 | 4 | 1.7552 / 27.5 | element 8 |
| 15 | -18.5 | 1.5 | 1.5168 / 64.1 | element 9 |
| 16 | 60 | d16 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -0.58 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 8.74 | mm | 0.035 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -13.52 | mm | 0.06 | printed | column Ff of Table 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -16.81 | mm | 0.06 | printed | column Ff of Table 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -19.29 | mm | 0.06 | printed | column Ff of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focus lies behind the last surface as seen from the eye by a negative distance, that is,
  inside the eyepiece. The patent prints it as Ff.
- The table is turned around: it starts at the eye, and the light runs from the eye to the focus of
  the telescope or microscope. The patent lists the surfaces from the objective side. The first
  space is the printed eye relief ER.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

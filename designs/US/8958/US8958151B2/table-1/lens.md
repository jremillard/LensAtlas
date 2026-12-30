# Eyepiece, 8 elements, 17.5 to 8.75 mm

- lens: US8958151B2/table-1
- source: US8958151B2
- example: Table 1, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 8.75
- f_number: not given
- half_field_deg: 32 to 40
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular zoom optical system and optical
instrument". It has 8 elements with spherical surfaces only. The focal length is 17.5 to 8.75 mm,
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

| position | focal length | F-number | half field (deg) | d1 | d4 | d9 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | not given | 32 | 17.2 | 18.89 | 18.44 | -14.492936 |
| 2 | 12.4 | not given | not given | 14.7 | 10.83 | 29.7 | -17.702047 |
| 3 | 8.75 | not given | 40 | 15.1 | 0.7 | 42.3 | -20.159397 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | eye |
| 2 | -114.92 | 1.5 | 1.8052 / 25.4 | element 1 |
| 3 | 60 | 8.1 | 1.6935 / 53.2 | element 2 |
| 4 | -24.468 | d4 | air | conic |
| 5 | 80 | 2 | 1.8052 / 25.4 | element 3 |
| 6 | 34 | 12.2 | 1.7292 / 54.7 | element 4 |
| 7 | -64 | 0.2 | air |  |
| 8 | 36.5 | 6.5 | 1.6516 / 58.5 | element 5 |
| 9 | 170 | d9 | air |  |
| 10 | -64 | 1.2 | 1.5168 / 64.1 | element 6 |
| 11 | 36.5 | 3.7 | air |  |
| 12 | -36.5 | 4.5 | 1.7174 / 29.5 | element 7 |
| 13 | -17.5 | 1.5 | 1.5168 / 64.1 | element 8 |
| 14 | 66.438 | d14 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -0.72 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 12.4 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 8.75 | mm | 0.035 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -14.49 | mm | 0.06 | printed | column Ff of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -17.7 | mm | 0.06 | printed | column Ff of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -20.16 | mm | 0.06 | printed | column Ff of Table 2 in text.md |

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

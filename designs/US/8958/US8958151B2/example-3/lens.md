# Eyepiece, 7 elements, 17.5 to 8.75 mm

- lens: US8958151B2/example-3
- source: US8958151B2
- example: Example 3, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 8.75
- f_number: not given
- half_field_deg: 30 to 38
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular zoom optical system and optical
instrument". It has 7 elements with spherical surfaces only. The focal length is 17.5 to 8.75 mm,
with a half field of 30 to 38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d1 | d4 | d9 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | not given | 30 | 18 | 20 | 20.15 | -11.442623 |
| 2 | 12.1 | not given | not given | 15.6 | 11.14 | 32.74 | -14.725638 |
| 3 | 8.75 | not given | 38 | 16.4 | 0.74 | 44.87 | -16.904853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | eye |
| 2 | -131.88 | 1.5 | 1.8052 / 25.4 | element 1 |
| 3 | 56.5 | 8.2 | 1.6935 / 53.2 | element 2 |
| 4 | -24.468 | d4 | air | conic |
| 5 | 68.77 | 1.5 | 1.8052 / 25.4 | element 3 |
| 6 | 34.5 | 11.5 | 1.7292 / 54.7 | element 4 |
| 7 | -70 | 0.2 | air |  |
| 8 | 48.5 | 6 | 1.6204 / 60.3 | element 5 |
| 9 | 1000 | d9 | air |  |
| 10 | -36.1 | 5.5 | 1.8052 / 25.4 | element 6 |
| 11 | -15 | 1.5 | 1.7 / 48.1 | element 7 |
| 12 | 32 | d12 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -0.78 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 8.75 | mm | 0.035 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -11.44 | mm | 0.06 | printed | column Ff of Table 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -14.73 | mm | 0.06 | printed | column Ff of Table 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -16.9 | mm | 0.06 | printed | column Ff of Table 8 in text.md |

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

# Zoom projection lens, 11 elements, 16.74 to 26.7 mm, f/2.21 to 2.97

- lens: US7529036B2/example-4
- source: US7529036B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.74 to 26.7
- f_number: 2.21 to 2.97
- half_field_deg: 33.7 to 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.74 to 26.7 mm at f/2.21 to 2.97,
with a half field of 33.7 degrees at the wide end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2.21 | 33.7 | 21.88 | 0.5 | 33.5 | -0.4622671 |
| 2 | 21.14 | 2.54 | 27.7 | 11.69 | 2.17 | 38.54 | -0.5583417 |
| 3 | 26.7 | 2.97 | 22.4 | 3.67 | 4.61 | 44.48 | -0.7077995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.678 | 4.8 | 1.51633 / 64.1 | element 1 |
| 2 | 1834.292 | 0.5 | air |  |
| 3 | 44.849 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 20.351 | 5.01 | air |  |
| 5 | 83.172 | 1.4 | 1.744 / 44.8 | element 3 |
| 6 | 22.503 | 3.46 | air |  |
| 7 | 110.743 | 3 | 1.78472 / 25.7 | element 4 |
| 8 | -115.394 | 1.3 | 1.58913 / 61.2 | element 5 |
| 9 | 34.851 | d9 | air |  |
| 10 | 80.877 | 2.85 | 1.83481 / 42.7 | element 6 |
| 11 | -101.83 | 26.1 | air |  |
| 12 | 39.338 | 4.07 | 1.58913 / 61.2 | element 7 |
| 13 | -31.928 | d13 | air |  |
| 14 | -46.651 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -49.128 | 1.79 | air | asphere |
| 16 | -20.908 | 1.2 | 1.78472 / 25.7 | element 9 |
| 17 | 82.725 | 1.07 | air |  |
| 18 | 133.987 | 3.64 | 1.51633 / 64.1 | element 10 |
| 19 | -33.571 | 0.54 | air |  |
| 20 | -56.039 | 3.73 | 1.62004 / 36.3 | element 11 |
| 21 | -19.282 | d21 | air |  |
| 22 | infinity | 3 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -215.9165614 | 1.6287301E-03 | -1.3393965E-03 | 4.1783341E-04 | -5.6796213E-05 | 1.7385895E-06 | 3.7114769E-07 | -2.6615855E-08 | -1.3336433E-09 | 1.2436743E-10 |
| 15 | -484.9157409 | 1.6032325E-03 | -1.5713781E-03 | 4.8880234E-04 | -5.7149848E-05 | 6.5518823E-09 | 4.2170928E-07 | 1.8090702E-08 | -7.2873053E-09 | 3.5511789E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.067 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 21.14 | mm | 0.0846 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 26.7 | mm | 0.107 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.

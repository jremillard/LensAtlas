# Zoom lens with a lens pair in front that corrects camera shake, 10 elements, 37.9 to 107 mm

- lens: US5387999A/embodiment-6
- source: US5387999A
- example: Table 6, sixth embodiment and taking lens in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.9 to 107
- f_number: 4.1 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Camera shake compensating optical system". It has
10 elements and 6 aspheric surfaces. The focal length is 37.9 to 107 mm at f/4.1 to 7.9. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d16 | d20 |
|---|---|---|---|---|---|
| 1 | 37.9 | 4.1 | 2.5 | 13.538 | 7.059023 |
| 2 | 63.665 | not given | 9.281 | 7.094 | 22.18152 |
| 3 | 107 | 7.9 | 17.763 | 2 | 42.70851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.729 | 3.892 | 1.5251 / 56.38 | element 1 |
| 2 | -500 | 0.8 | air |  |
| 3 | -500 | 1.2 | 1.5251 / 56.38 | element 2 |
| 4 | 43.478 | 2.108 | air |  |
| 5 | 45.249 | 1.4 | 1.84666 / 23.82 | element 3 |
| 6 | 34.554 | 0.6 | air | asphere |
| 7 | 19.472 | 4.8 | 1.4931 / 83.58 | element 4 |
| 8 | 111.288 | d8 | air |  |
| 9 | 159.975 | 1.563 | 1.72 / 54.71 | element 5, asphere |
| 10 | 9.346 | 1.875 | 1.67339 / 29.25 | element 6 |
| 11 | 14.707 | 1.938 | air | asphere |
| 12 | infinity | 1.25 | air |  |
| 13 | 23.35 | 1.438 | 1.8335 / 21 | element 7 |
| 14 | 16.949 | 4.8 | 1.51728 / 69.43 | element 8 |
| 15 | -10.609 | 0.188 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -45.439 | 3.8 | 1.84666 / 23.82 | element 9, asphere |
| 18 | -29.178 | 3.45 | air |  |
| 19 | -11.467 | 1.4 | 1.6968 / 56.47 | element 10, asphere |
| 20 | -602.199 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.3301727E-06 | 1.2235027E-08 | -1.1539892E-10 | 6.1206229E-13 | -8.6583795E-16 |
| 9 | 0 | -1.066884E-04 | 6.5794475E-08 | -3.0296544E-09 | 1.5488483E-11 | -6.8126753E-15 |
| 11 | 0 | 1.9501904E-05 | 1.967976E-06 | 1.7263757E-08 | 4.4427887E-11 | 1.5765695E-13 |
| 15 | 0 | 1.5471185E-05 | -2.2085946E-07 | -8.5576839E-09 | 1.2778241E-11 | 1.2024363E-13 |
| 17 | 0 | 3.255336E-05 | -4.5499756E-07 | 9.8116623E-09 | -9.6690819E-11 | 4.5863179E-13 |
| 19 | 0 | 5.19335E-05 | 1.3296847E-07 | 3.0176792E-09 | -1.8781503E-11 | 1.3524501E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | Table 6, sixth embodiment and taking lens in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | Table 6, sixth embodiment and taking lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 4 are the lens pair that corrects camera shake; one of its two lenses moves sideways
  by 1.4 mm for 1 degree. It is shown centered.
- The focal lengths 37.9 and 107 come from table 13; the heading of table 6 prints 37.7 to 106.5.
  The table gives 37.88 and 107.00.
- Surfaces 12 and 16 are planes in air; the patent does not say which one is the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

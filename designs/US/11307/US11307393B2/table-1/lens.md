# Zoom lens, 18 elements, 16.5 to 48.6 mm, f/2.9

- lens: US11307393B2/table-1
- source: US11307393B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.6
- f_number: 2.9
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, interchangeable lens, and
imaging apparatus". It has 18 elements and 6 aspheric surfaces. The focal length is 16.5 to 48.6 mm
at f/2.9, with a half field of 42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 2.9 | 42 | 1.25 | 6.218 | 27.029 | 1.491 | 13.817 | 39.247071 |
| 2 | 28 | 2.9 | not given | 10.231 | 6.796 | 11.477 | 8.698 | 6.61 | 50.001593 |
| 3 | 48.6 | 2.9 | not given | 34.205 | 8.317 | 4.05 | 13.562 | 1.751 | 61.926324 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.94 | 2.17 | 1.85896 / 22.73 | element 1 |
| 2 | 125 | 4.08 | 1.741 / 52.64 | element 2 |
| 3 | 303.72 | 0.15 | air |  |
| 4 | 63.693 | 6.42 | 1.734 / 51.47 | element 3 |
| 5 | 198.47 | d5 | air |  |
| 6 | 123.44 | 0.1 | 1.5297 / 42.7 | element 4, asphere |
| 7 | 68.456 | 1.5 | 1.804 / 46.53 | element 5 |
| 8 | 16.537 | 8.56 | air |  |
| 9 | -51.212 | 1.2 | 1.804 / 46.53 | element 6 |
| 10 | 66.763 | 5 | 1.738 / 32.33 | element 7 |
| 11 | -47.401 | 0.12 | 1.5297 / 42.7 | element 8 |
| 12 | -44.02 | d12 | air | asphere |
| 13 | -33.451 | 0.9 | 1.734 / 51.47 | element 9 |
| 14 | 33.451 | 3.75 | 1.85883 / 30 | element 10 |
| 15 | -424.93 | d15 | air |  |
| 16 | infinity | 1.4 | air | stop |
| 17 | 41.636 | 6.2 | 1.497 / 81.54 | element 11, asphere |
| 18 | -62.583 | 0.2 | air | asphere |
| 19 | 75.999 | 6.88 | 1.59522 / 67.73 | element 12 |
| 20 | -33.02 | 1.21 | 1.84666 / 23.78 | element 13 |
| 21 | -51.212 | d21 | air |  |
| 22 | -140.16 | 1.2 | 1.801 / 34.97 | element 14 |
| 23 | 22.069 | 4.32 | 1.92286 / 20.88 | element 15 |
| 24 | 53.657 | d24 | air |  |
| 25 | 43.199 | 1.1 | 2.001 / 29.13 | element 16 |
| 26 | 19.825 | 6.3 | 1.497 / 81.61 | element 17 |
| 27 | 116.85 | 0.32 | air |  |
| 28 | 47.716 | 7.65 | 1.497 / 81.54 | element 18, asphere |
| 29 | -33.842 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.55019E-05 | -2.2245E-08 | 2.5137E-11 | 1.87942E-15 |
| 12 | 0 | 3.29948E-06 | -4.54242E-09 | -6.26158E-11 | 3.89206E-13 |
| 17 | 0 | -9.95529E-06 | -2.30967E-09 | -2.60998E-11 | 9.49283E-14 |
| 18 | 0 | -1.02858E-06 | -2.30427E-09 | -3.63509E-11 | 9.32441E-14 |
| 28 | 0 | -3.22716E-06 | 5.53584E-09 | -3.85931E-11 | 8.74751E-14 |
| 29 | 0 | 1.10134E-06 | -1.08719E-08 | 2.37398E-12 | -1.65988E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

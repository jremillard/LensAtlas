# Zoom lens, 14 elements, 20.5 to 34 mm, f/2.85 to 2.89

- lens: US6320698B1/table-2
- source: US6320698B1
- example: Table 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.5 to 34
- f_number: 2.85 to 2.89
- half_field_deg: 47.62 to 32.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with vibration reduction function". It
has 14 elements and one aspheric surface. The focal length is 20.5 to 34 mm at f/2.85 to 2.89, with
a half field of 47.62 to 32.32 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 20.5 | 2.85 | 47.62 | 17.80931 | 3.60321 | 9.14332 | 38.597381 |
| 2 | 34 | 2.89 | 32.32 | 1.49721 | 11.73891 | 1.00762 | 50.219936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.5289 | 2.5 | 1.77279 / 49.45 | element 1, asphere |
| 2 | 19.4095 | 13 | air |  |
| 3 | -82.4606 | 2 | 1.78797 / 47.47 | element 2 |
| 4 | 38.9679 | 2.8 | air |  |
| 5 | 153.9449 | 4 | 1.75692 / 31.62 | element 3 |
| 6 | -153.9449 | 0.2 | air |  |
| 7 | 34.8138 | 3.5 | 1.75692 / 31.62 | element 4 |
| 8 | 51.6962 | d8 | air |  |
| 9 | 43.0163 | 1.2 | 1.71736 / 29.46 | element 5 |
| 10 | 22.359 | 5.5 | 1.5186 / 69.98 | element 6 |
| 11 | -56.7508 | 3.3043 | air |  |
| 12 | 48.3572 | 3 | 1.713 / 53.93 | element 7 |
| 13 | 434.2482 | d13 | air |  |
| 14 | -63.7697 | 1.2 | 1.7481 / 52.3 | element 8 |
| 15 | 22.25 | 4 | 1.80518 / 25.35 | element 9 |
| 16 | 76.7021 | d16 | air |  |
| 17 | 28.7572 | 3 | 1.65844 / 50.84 | element 10 |
| 18 | 68.4386 | 1.5 | air |  |
| 19 | 67.8965 | 2 | 1.7847 / 26.05 | element 11 |
| 20 | 27.6436 | 2.5 | air |  |
| 21 | 2047.9031 | 4 | 1.79668 / 45.37 | element 12 |
| 22 | -50.1414 | 0.2 | air |  |
| 23 | 105.9867 | 8 | 1.6228 / 57.03 | element 13 |
| 24 | -20.35 | 1.7 | 1.86074 / 23.01 | element 14 |
| 25 | -44.6298 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 4.78E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.597 | mm | 0.154 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.219 | mm | 0.201 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

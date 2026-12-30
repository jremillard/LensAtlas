# Zoom lens for a 35 mm camera, 8 elements, 36.21 to 68 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-7
- source: US4726666A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.21 to 68
- f_number: 3.6 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens for a 35 mm camera with two groups, a negative one in front and a positive one
behind. The last lens is thin and has two aspheric faces. 8 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.21 | 3.6 | 32 | 30 | 38.29 |
| 2 | 51.24 | not given | not given | 11.8 | 47.09 |
| 3 | 68 | 4.6 | 17.5 | 1 | 56.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.148 | 1.5 | 1.72342 / 38.0 | element 1 |
| 2 | 30.153 | 2.7 | air |  |
| 3 | 58.962 | 1.4 | 1.80610 / 40.9 | element 2 |
| 4 | 28.402 | 4 | air |  |
| 5 | 30.721 | 3.5 | 1.78470 / 26.2 | element 3 |
| 6 | 85.465 | d6 | air |  |
| 7 | 18.469 | 4.3 | 1.58913 / 61.0 | element 4 |
| 8 | 453.029 | 2.4 | air |  |
| 9 | 15.966 | 3 | 1.58913 / 61.0 | element 5 |
| 10 | 26.084 | 1.3 | air |  |
| 11 | 420.323 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 14.719 | 2.8 | air |  |
| 13 | 18.365 | 2.7 | 1.56700 / 34.0 | element 7, asphere |
| 14 | -67.124 | 0.4 | air | asphere |
| 15 | -205.437 | 1 | 1.56732 / 42.8 | element 8 |
| 16 | 41.245 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 3.21652 | -4.3973E-05 | -3.1275E-06 | -1.9183E-07 | -8.4332E-09 | 8.9591E-11 | 9.3258E-11 | 1.8792E-11 | 6.1837E-13 |
| 14 | -138.155 | 2.0441E-05 | 1.75005E-06 | 1.7328E-07 | 2.02538E-08 | 2.807E-09 | 4.2797E-10 | 6.5876E-11 | 1.37214E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.21 | mm | 0.1448 | printed | table of embodiment 7 in text.md |
| f_2 | focal length | position 2 | 51.24 | mm | 0.205 | printed | table of embodiment 7 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | table of embodiment 7 in text.md |
| bf_1 | back focal distance | position 1 | 38.29 | mm | 0.115 | printed | table of embodiment 7 in text.md |
| bf_2 | back focal distance | position 2 | 47.09 | mm | 0.141 | printed | table of embodiment 7 in text.md |
| bf_3 | back focal distance | position 3 | 56.9 | mm | 0.171 | printed | table of embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -61.95 and 36.25 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

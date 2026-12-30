# Zoom lens for a 35 mm camera, 8 elements, 36.23 to 68 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-4
- source: US4726666A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.23 to 68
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
| 1 | 36.23 | 3.6 | 32 | 30 | 38.51 |
| 2 | 51.26 | not given | not given | 11.8 | 47.31 |
| 3 | 68 | 4.6 | 17.5 | 1 | 57.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.701 | 1.5 | 1.72342 / 38.0 | element 1 |
| 2 | 28.754 | 2.7 | air |  |
| 3 | 61.376 | 1.4 | 1.80610 / 40.9 | element 2 |
| 4 | 30.165 | 4 | air |  |
| 5 | 31.493 | 3.5 | 1.80518 / 25.4 | element 3 |
| 6 | 84.76 | d6 | air |  |
| 7 | 18.19 | 4.3 | 1.58913 / 61.0 | element 4 |
| 8 | 275.556 | 2.4 | air |  |
| 9 | 15.885 | 3 | 1.58913 / 61.0 | element 5 |
| 10 | 25.604 | 1.3 | air |  |
| 11 | 374.624 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 14.424 | 2.8 | air |  |
| 13 | 17.86 | 2.7 | 1.62588 / 35.7 | element 7 |
| 14 | -113.902 | 0.4 | air |  |
| 15 | -273.101 | 1 | 1.67003 / 47.3 | element 8, asphere |
| 16 | 47.839 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|---|
| 15 | 5.291 | -1.3606E-05 | -1.3228E-06 | -1.78923E-07 | -2.0266E-08 | -1.4326E-09 | 3.1369E-13 | 1.67136E-11 | 2.60131E-14 |
| 16 | 32.2787 | 7.5463E-06 | -1.6524E-06 | -2.7755E-07 | -2.5254E-08 | -1.6251E-09 | -8.8997E-11 | -1.0505E-11 | -6.9858E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.23 | mm | 0.1449 | printed | table of embodiment 4 in text.md |
| f_2 | focal length | position 2 | 51.26 | mm | 0.205 | printed | table of embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | table of embodiment 4 in text.md |
| bf_1 | back focal distance | position 1 | 38.51 | mm | 0.116 | printed | table of embodiment 4 in text.md |
| bf_2 | back focal distance | position 2 | 47.31 | mm | 0.142 | printed | table of embodiment 4 in text.md |
| bf_3 | back focal distance | position 3 | 57.12 | mm | 0.171 | printed | table of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.58193 for the index of element 4. It is 1.58913, the glass of element 5: with
  it all printed focal lengths and image distances follow to four digits.
- Two of the exponents of the aspheric terms of surface 15 are printed as "A6" and "A7". They are P6
  and P7.
- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -61.95 and 36.3 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 9 elements, 36.5 to 102.001 mm, f/2.89 to 5.9

- lens: US5182673A/embodiment-20
- source: US5182673A
- example: Embodiment 20 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 102.001
- f_number: 2.89 to 5.9
- half_field_deg: 31.7 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36.5 to 102.001 mm at f/2.89 to 5.9,
with a half field of 31.7 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.5 | 2.89 | 31.7 | 28.561 | 7.111126 |
| 2 | 61 | not given | not given | 11.198 | 17.314 |
| 3 | 102.001 | 5.9 | 11.75 | 0.8 | 34.38692 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -93.133 | 0.8 | 1.863 / 41.53 | element 1 |
| 2 | 34.789 | 2.409 | air |  |
| 3 | 39.783 | 3.158 | 1.84666 / 23.83 | element 2 |
| 4 | 180.181 | d4 | air |  |
| 5 | 19.481 | 4.699 | 1.50378 / 66.89 | element 3 |
| 6 | -141.457 | 1.778 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 21.745 | 3.282 | 1.51728 / 69.68 | element 4, asphere |
| 9 | -254.982 | 0.475 | air |  |
| 10 | -64.863 | 1.947 | 1.883 / 40.8 | element 5 |
| 11 | 17.437 | 5.949 | 1.497 / 81.61 | element 6 |
| 12 | -42.406 | 16.689 | air |  |
| 13 | 130.274 | 2.069 | 1.68893 / 31.16 | element 7 |
| 14 | -264.196 | 5.273 | air |  |
| 15 | -13.402 | 0.8 | 1.7725 / 49.62 | element 8, asphere |
| 16 | 121.43 | 4.311 | 1.84666 / 23.83 | element 9 |
| 17 | -55.099 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.613073 | -8.17323E-06 | -4.29432E-08 | -5.82866E-11 | -1.38686E-12 |
| 15 | -0.458536 | -8.5713E-06 | -3.91212E-08 | 4.28736E-11 | -6.47864E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 102.001 | mm | 0.408 | printed | Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 1 is printed as 93.133, without a minus sign. Used here: -93.133. The three
  printed focal lengths prove it.
- The table was read by an AI from the text of the patent and traced before it was taken.

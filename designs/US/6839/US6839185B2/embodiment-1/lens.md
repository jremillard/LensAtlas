# Compact wide zoom lens for a digital camera, 5.93-16.8 mm, f/2.57, embodiment 1

- lens: US6839185B2/embodiment-1
- source: US6839185B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 16.78
- f_number: 2.57 to 4.37
- half_field_deg: 39.42 to 15.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 9 elements and 4 aspheric surfaces. The focal length is
5.93 to 16.78 mm at f/2.57 to 4.37, with a half field of 39.42 to 15.62 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.57 | 39.42 | 19.122 | 3.702 | 4.682 | 1.001265 |
| 2 | 9.97 | not given | not given | 7.794 | 9.038 | 4.621 | 1.001075 |
| 3 | 16.78 | 4.37 | 15.62 | 1.5 | 19.126 | 3.181 | 1.00076 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.662 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 8.256 | 2.33 | air |  |
| 3 | 26.681 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 8.434 | 2.86 | air | asphere |
| 5 | 16.288 | 2.46 | 1.76182 / 26.61 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.987 | 1.83 | 1.7725 / 49.62 | element 4, asphere |
| 9 | 32.778 | 1.7 | air |  |
| 10 | 13.503 | 2.76 | 1.84666 / 23.78 | element 5 |
| 11 | 5 | 2.57 | 1.48749 / 70.44 | element 6 |
| 12 | 12.108 | 0.3 | air |  |
| 13 | 28.558 | 1.52 | 1.60311 / 60.69 | element 7 |
| 14 | -30.794 | d14 | air | asphere |
| 15 | 17.395 | 1.77 | 1.58913 / 61.25 | element 8, asphere |
| 16 | 73.084 | d16 | air |  |
| 17 | infinity | 1.98 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.78493E-04 | -4.57252E-06 | 2.85397E-07 | -1.90695E-08 | 5.07288E-10 | -1.90194E-12 | -1.68241E-13 | 2.3137E-15 |
| 8 | 0 | -8.54569E-05 | -3.6018E-07 | -3.63648E-08 | 9.61335E-10 | 0 | 0 | 0 | 0 |
| 14 | 0 | 1.67112E-04 | 6.29478E-06 | -3.96383E-07 | 2.14222E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.51122E-05 | 2.94709E-06 | -1.16281E-07 | 2.05071E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 9.97 | mm | 0.0399 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16.78 | mm | 0.0671 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

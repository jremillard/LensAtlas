# Compact wide zoom lens for a digital camera, 5.98-16.9 mm, f/2.62, embodiment 6

- lens: US6839185B2/embodiment-6
- source: US6839185B2
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 16.88
- f_number: 2.62 to 4.51
- half_field_deg: 39.18 to 15.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 10 elements and 4 aspheric surfaces. The focal length is
5.98 to 16.88 mm at f/2.62 to 4.51, with a half field of 39.18 to 15.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.98 | 2.62 | 39.18 | 18.638 | 4.318 | 4.528 | 1.000648 |
| 2 | 10.05 | not given | not given | 7.515 | 8.821 | 5.079 | 1.00032 |
| 3 | 16.88 | 4.51 | 15.52 | 1.879 | 19.281 | 3.094 | 1.000498 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.911 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 9.332 | 1.43 | air |  |
| 3 | 14.88 | 1.4 | 1.8061 / 40.74 | element 2 |
| 4 | 7.003 | 3.5 | air | asphere |
| 5 | 14.03 | 3.37 | 1.72825 / 28.32 | element 3 |
| 6 | -46.632 | 1 | 1.834 / 37.34 | element 4 |
| 7 | 77.937 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 9.009 | 1.92 | 1.7725 / 49.62 | element 5, asphere |
| 10 | 51.825 | 1.69 | air |  |
| 11 | 11.244 | 1.05 | 1.84666 / 23.78 | element 6 |
| 12 | 5 | 2.68 | 1.63854 / 55.45 | element 7 |
| 13 | 6.754 | 0.46 | air |  |
| 14 | 17.306 | 1.56 | 1.48749 / 70.44 | element 8 |
| 15 | -40.559 | d15 | air | asphere |
| 16 | 22.283 | 1.85 | 1.58913 / 61.25 | element 9, asphere |
| 17 | -426.355 | d17 | air |  |
| 18 | infinity | 1.43 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.19923E-04 | -7.49996E-06 | 3.11483E-07 | -1.90421E-08 | 3.91258E-10 | -2.01103E-12 | -5.49008E-14 | 3.1987E-16 |
| 9 | 0 | -9.62105E-05 | -9.78873E-07 | 1.62625E-08 | -8.46903E-10 | 0 | 0 | 0 | 0 |
| 15 | 0 | 1.62639E-04 | 2.90705E-05 | -3.68616E-06 | 2.00067E-07 | 0 | 0 | 0 | 0 |
| 16 | 0 | -1.57048E-05 | 5.24326E-06 | -2.3962E-07 | 4.62003E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

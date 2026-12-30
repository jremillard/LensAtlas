# Compact wide zoom lens for a digital camera, 5.97-16.9 mm, f/2.61, embodiment 8

- lens: US6839185B2/embodiment-8
- source: US6839185B2
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.61 to 4.45
- half_field_deg: 39.2 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 10 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.88 mm at f/2.61 to 4.45, with a half field of 39.2 to 15.54 degrees. The table gives 3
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
| 1 | 5.97 | 2.61 | 39.2 | 19.15 | 4.913 | 3.979 | 1.000517 |
| 2 | 10.05 | not given | not given | 7.743 | 9.215 | 4.673 | 1.000124 |
| 3 | 16.88 | 4.45 | 15.54 | 1.892 | 19.304 | 3.074 | 1.000468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.729 | 1.2 | 1.713 / 53.94 | element 1 |
| 2 | 9.038 | 1.74 | air |  |
| 3 | 15.598 | 1.2 | 1.7433 / 49.33 | element 2 |
| 4 | 7.056 | 3.7 | air | asphere |
| 5 | 13.749 | 3.39 | 1.68893 / 31.16 | element 3 |
| 6 | -53.4 | 1 | 1.835 / 42.98 | element 4 |
| 7 | 64.604 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 9.192 | 1.87 | 1.7725 / 49.62 | element 5, asphere |
| 10 | 45.61 | 0.87 | air |  |
| 11 | 12.64 | 2.45 | 1.84666 / 23.78 | element 6 |
| 12 | 5 | 2.68 | 1.58913 / 61.25 | element 7 |
| 13 | 6.947 | 0.4 | air |  |
| 14 | 14.423 | 1.65 | 1.48749 / 70.44 | element 8 |
| 15 | -28.923 | d15 | air | asphere |
| 16 | 21.317 | 1.96 | 1.63854 / 55.45 | element 9, asphere |
| 17 | 282.8 | d17 | air |  |
| 18 | infinity | 1.43 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.28735E-04 | -3.95505E-06 | 1.71512E-09 | -5.76704E-09 | 1.88632E-10 | -5.01533E-12 | 8.46845E-14 | -9.53474E-16 |
| 9 | 0 | -9.8168E-05 | 2.13804E-07 | -7.01685E-08 | 1.49964E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | 1.02941E-04 | 1.46109E-05 | -1.82418E-06 | 8.25168E-08 | 0 | 0 | 0 | 0 |
| 16 | 0 | 1.53668E-05 | 6.06988E-07 | 1.88462E-08 | -3.07013E-10 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

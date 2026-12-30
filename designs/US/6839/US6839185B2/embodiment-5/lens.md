# Compact wide zoom lens for a digital camera, 5.97-16.9 mm, f/2.63, embodiment 5

- lens: US6839185B2/embodiment-5
- source: US6839185B2
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.63 to 4.45
- half_field_deg: 39.2 to 15.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 10 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.88 mm at f/2.63 to 4.45, with a half field of 39.2 to 15.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.63 | 39.2 | 19.405 | 3.699 | 4.5 | 0.994078 |
| 2 | 10.05 | not given | not given | 7.72 | 8.423 | 4.725 | 0.9932045 |
| 3 | 16.88 | 4.45 | 15.52 | 1.5 | 18.227 | 3.147 | 0.9918887 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.496 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 16.278 | 0.72 | air |  |
| 3 | 23.189 | 1.2 | 1.7725 / 49.62 | element 2 |
| 4 | 9.559 | 0.96 | air |  |
| 5 | 13.135 | 1.2 | 1.8061 / 40.74 | element 3 |
| 6 | 7.003 | 2.87 | air | asphere |
| 7 | 14.607 | 2.69 | 1.72825 / 28.32 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 9.56 | 1.82 | 1.7725 / 49.62 | element 5, asphere |
| 11 | 55.32 | 1.96 | air |  |
| 12 | 12.112 | 1.78 | 1.84666 / 23.78 | element 6 |
| 13 | 5 | 2.75 | 1.58913 / 61.25 | element 7 |
| 14 | 7.662 | 0.42 | air |  |
| 15 | 21.473 | 1.59 | 1.48749 / 70.44 | element 8 |
| 16 | -23.241 | d16 | air | asphere |
| 17 | 18.125 | 1.85 | 1.58913 / 61.25 | element 9, asphere |
| 18 | 137.234 | d18 | air |  |
| 19 | infinity | 1.43 | 1.5168 / 64.2 | element 10 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -3.77077E-04 | -7.57114E-06 | 3.24559E-07 | -2.06841E-08 | 4.43898E-10 | -1.72365E-12 | -9.21068E-14 | 7.60642E-16 |
| 10 | 0 | -9.00752E-05 | 3.09052E-08 | -7.16556E-08 | 2.25617E-09 | 0 | 0 | 0 | 0 |
| 16 | 0 | 1.02677E-04 | 1.82551E-05 | -1.97083E-06 | 9.81276E-08 | 0 | 0 | 0 | 0 |
| 17 | 0 | -1.59462E-05 | 4.76213E-06 | -2.24929E-07 | 4.30948E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 7 is printed as 1.7825. It was read as 1.72825, which is the glass with the
  printed Abbe number 28.32 (it also stands in two other examples). Then the three focal lengths
  follow, and the image lies 0.99 mm behind the filter, as in all other examples (1.00 mm).
- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

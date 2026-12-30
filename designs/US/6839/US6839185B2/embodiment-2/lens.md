# Compact wide zoom lens for a digital camera, 5.97-16.9 mm, f/2.58, embodiment 2

- lens: US6839185B2/embodiment-2
- source: US6839185B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.86
- f_number: 2.58 to 4.34
- half_field_deg: 39.21 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 9 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.86 mm at f/2.58 to 4.34, with a half field of 39.21 to 15.54 degrees. The table gives 3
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
| 1 | 5.97 | 2.58 | 39.21 | 19.779 | 3.698 | 4.634 | 1.000177 |
| 2 | 10.04 | not given | not given | 7.964 | 8.63 | 4.767 | 1.000346 |
| 3 | 16.86 | 4.34 | 15.54 | 1.5 | 18.336 | 3.483 | 1.000708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.932 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 9.292 | 1.61 | air |  |
| 3 | 17.366 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.227 | 2.86 | air | asphere |
| 5 | 15.005 | 2.68 | 1.74077 / 27.76 | element 3 |
| 6 | -2231.448 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.417 | 1.81 | 1.7725 / 49.62 | element 4, asphere |
| 9 | 44.394 | 1.57 | air |  |
| 10 | 15.037 | 3.2 | 1.84666 / 23.78 | element 5 |
| 11 | 5 | 2.7 | 1.5168 / 64.2 | element 6 |
| 12 | 11.073 | 0.33 | air |  |
| 13 | 32.514 | 1.46 | 1.6968 / 55.46 | element 7 |
| 14 | -30.513 | d14 | air | asphere |
| 15 | 16.788 | 1.85 | 1.58913 / 61.25 | element 8, asphere |
| 16 | 77.251 | d16 | air |  |
| 17 | infinity | 1.43 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.65774E-04 | -6.98063E-06 | 3.31239E-07 | -2.10223E-08 | 4.75955E-10 | -1.53407E-12 | -1.26119E-13 | 1.38231E-15 |
| 8 | 0 | -8.29422E-05 | -3.4954E-07 | -4.2206E-08 | 1.43521E-09 | 0 | 0 | 0 | 0 |
| 14 | 0 | 8.62336E-05 | 1.08403E-05 | -1.14432E-06 | 5.555E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.42708E-05 | 3.15235E-06 | -1.33726E-07 | 2.51387E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.86 | mm | 0.0674 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

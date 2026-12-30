# Zoom lens for a digital camera, 9 elements, 8.42 to 23.8 mm, f/2.8 to 5.4

- lens: US6333823B1/embodiment-6
- source: US6333823B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.42 to 23.8
- f_number: 2.8 to 5.4
- half_field_deg: 29 to 10.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax for a digital camera with a small sensor. The front and the last group stand
still, the groups between them move. 9 elements, 1 aspheric surface, and a glass plate in front of
the sensor.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.42 | 2.8 | 29 | 2 | 19.637 | 11.043 | 6.693 | -0.0023 |
| 2 | 20.6 | 4.5 | 12.2 | 9.868 | 11.769 | 3.483 | 14.253 | -0.005 |
| 3 | 23.8 | 5.4 | 10.7 | 9.375 | 12.262 | 0.692 | 17.043 | -0.0049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.136 | 5.696 | 1.48749 / 70.2 | element 1 |
| 2 | 110.594 | d2 | air |  |
| 3 | 21.5 | 1.4 | 1.83400 / 37.2 | element 2 |
| 4 | 7.105 | 4.474 | air |  |
| 5 | -90.229 | 1.3 | 1.77250 / 49.6 | element 3 |
| 6 | 14.565 | 0.144 | air |  |
| 7 | 11.145 | 3.2 | 1.80518 / 25.4 | element 4 |
| 8 | 38.776 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.246 | 2.93 | 1.49700 / 81.6 | element 5 |
| 11 | 88.917 | 0.1 | air |  |
| 12 | 9.951 | 2.634 | 1.48749 / 70.2 | element 6 |
| 13 | -229.365 | 1.2 | 1.84666 / 23.8 | element 7 |
| 14 | 27.591 | 1.31 | air |  |
| 15 | 22.139 | 1.3 | 1.66910 / 55.4 | element 8, asphere |
| 16 | 10.08 | d16 | air |  |
| 17 | -24.082 | 2 | 1.67270 / 32.1 | element 9 |
| 18 | -16.4 | 5 | air |  |
| 19 | infinity | 3.79 | 1.51633 / 64.1 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -7.326E-04 | -7.913E-06 | -3.993E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.42 | mm | 0.0337 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 20.6 | mm | 0.0824 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 23.8 | mm | 0.0952 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has no number in the printed table. It is surface 9 here, so all later surfaces have one
  number more than in the patent.
- The back face of the last plate is the image plane, within 0.01 mm.
- The patent prints -0.7913E-6 for A6 of the aspheric surface. With it the outer rays miss the focus
  by 0.1 mm in all three positions. With -0.7913E-5 the lens is sharp, and the term fits those of
  the other embodiments. The power of ten was corrected.
- The patent does not print the distance of the image. The last thickness is calculated: -0.002,
  -0.005, -0.005 mm at the 3 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

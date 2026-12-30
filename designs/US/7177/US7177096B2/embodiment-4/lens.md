# Zoom lens, 5 elements, 4.50 to 10.00 mm, f/3.5 to 5.2

- lens: US7177096B2/embodiment-4
- source: US7177096B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50 to 10.00
- f_number: 3.5 to 5.2
- half_field_deg: 35.8 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.50 to 10.00 mm at f/3.5 to 5.2, with a half field of 35.8
to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 4.50 | 3.5 | 35.8 | 5.64 | 4.2 | 1.071607 |
| 2 | 7.00 | 4.3 | 22.9 | 2.22 | 5.97 | 1.077965 |
| 3 | 10.00 | 5.2 | 16.2 | 0.38 | 8.09 | 1.082705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.521 | 0.6 | 1.775 / 41.6 | element 1 |
| 2 | 3.406 | 1.19 | air |  |
| 3 | 8.556 | 0.86 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 33.544 | d4 | air | asphere |
| 5 | 3.691 | 1.25 | 1.834 / 45.2 | element 3, asphere |
| 6 | 50 | 1.42 | 1.81307 / 26 | element 4 |
| 7 | 2.953 | 1.6 | 1.66626 / 55.2 | element 5 |
| 8 | 28.773 | d8 | air | asphere |
| 9 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -0.00013116 | -0.00019359 |
| 4 | 0 | -0.0013566 | -0.00027103 |
| 5 | 0 | -0.00045073 | 4e-05 |
| 8 | 0 | 0.0081004 | 0.002 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50 | mm | 0.018 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 10.00 | mm | 0.04 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.07 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.07 | mm | 0.0104 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.07 | mm | 0.0165 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

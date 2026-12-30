# Zoom lens, 5 elements, 5.9 to 16.1 mm, f/3 to 4.8

- lens: US7542215B2/example-4
- source: US7542215B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 16.1
- f_number: 3 to 4.8
- half_field_deg: 34.3 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.9 to 16.1 mm at f/3 to 4.8,
with a half field of 34.3 to 13.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.2 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 3 | 34.3 | 13.88304 | 6.71112 | 2.219503 |
| 2 | 9.5 | 3.6 | 21.9 | 5.98559 | 9.27231 | 2.219431 |
| 3 | 16.1 | 4.8 | 13.15 | 0.67974 | 13.96783 | 2.219252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.1754 | 0.8 | 1.85135 / 40.1 | element 1 |
| 2 | 4.9052 | 1.4855 | air | asphere |
| 3 | 7.5398 | 1.55 | 1.84666 / 23.78 | element 2 |
| 4 | 16.691 | d4 | air |  |
| 5 | 4.8144 | 1.8 | 1.5917 / 60.69 | element 3 |
| 6 | -85.3335 | 0.1 | air | asphere |
| 7 | 30 | 2.0939 | 1.84666 / 23.78 | element 4 |
| 8 | 5.7 | 0.4 | air |  |
| 9 | -74.8182 | 1 | 1.6935 / 53.22 | element 5 |
| 10 | -7.1904 | d10 | air | asphere |
| 11 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7139 | 3.2225E-04 | 9.3862E-08 | 1.7764E-07 | -2.1149E-09 |
| 6 | -100 | 1.78E-03 | 1.0296E-05 | -3.0951E-06 | -8.7885E-08 |
| 10 | -1.7543 | -6.5532E-04 | -2.1564E-05 | 1.1368E-05 | 8.707E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.21961 | mm | 0.00888 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.21961 | mm | 0.00888 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.21961 | mm | 0.00888 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

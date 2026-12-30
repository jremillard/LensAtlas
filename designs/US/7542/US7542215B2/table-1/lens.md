# Zoom lens, 5 elements, 6.2 to 17.6 mm, f/2.97 to 5.24

- lens: US7542215B2/table-1
- source: US7542215B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 17.6
- f_number: 2.97 to 5.24
- half_field_deg: 32.85 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.2 to 17.6 mm at f/2.97 to
5.24, with a half field of 32.85 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.35 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.2 | 2.97 | 32.85 | 10.57393 | 8.93466 | 0.545222 |
| 2 | 10 | 3.72 | 20.95 | 4.66186 | 12.19693 | 0.54534 |
| 3 | 17.6 | 5.24 | 12.1 | 0.49654 | 18.72145 | 0.545727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.5207 | 1 | 1.8061 / 40.94 | element 1 |
| 2 | 4.3036 | 1.6 | air | asphere |
| 3 | 7.9259 | 1.6 | 1.80809 / 22.76 | element 2 |
| 4 | 24.6773 | d4 | air |  |
| 5 | 4.067 | 2 | 1.6935 / 53.22 | element 3, asphere |
| 6 | -15.8434 | 0.1 | air | asphere |
| 7 | 24.7895 | 0.8 | 2.0033 / 28.27 | element 4 |
| 8 | 3.8309 | 0.7 | air |  |
| 9 | -68.6946 | 1.2 | 1.58332 / 59.1 | element 5 |
| 10 | -6.1314 | d10 | air | asphere |
| 11 | infinity | 0.76 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1842 | -6.5492E-04 | -4.9988E-05 | 1.7479E-06 | -1.3986E-07 |
| 5 | -0.6169 | 1.8811E-04 | 2.9052E-05 | 0 | 0 |
| 6 | 0 | 2.6076E-03 | -7.4667E-05 | 9.4235E-07 | 0 |
| 10 | 2.382 | -1.6692E-04 | 7.1725E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.54506 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54506 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 17.6 | mm | 0.0704 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.54506 | mm | 0.0088 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

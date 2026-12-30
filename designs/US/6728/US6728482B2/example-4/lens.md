# Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2 to 3.77

- lens: US6728482B2/example-4
- source: US6728482B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2 to 3.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 8 elements and 6 aspheric surfaces. The focal length is 4.5 to 12.9 mm at
f/2 to 3.77. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2 | not given | 1.5 | 11.012 | 1.496 | 3.226 | 0.750703 |
| 2 | 7.9 | 2.88 | not given | 3.255 | 4.659 | 7.489 | 1.831 | 0.751654 |
| 3 | 12.9 | 3.77 | not given | 1.5 | 1.072 | 12.982 | 1.68 | 0.752753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.847 | 0.8 | 1.85026 / 32.15 | element 1 |
| 2 | 9.507 | 1.2 | air |  |
| 3 | 18.529 | 1.878 | 1.522 / 52.2 | element 2, asphere |
| 4 | 37.877 | 0.8 | air |  |
| 5 | infinity | 8.2 | 1.84666 / 23.82 |  |
| 6 | infinity | d6 | air |  |
| 7 | -23.84 | 0.8 | 1.522 / 52.2 | element 3 |
| 8 | 5.612 | 0.5 | air | asphere |
| 9 | 6.897 | 2.3 | 1.84666 / 23.82 | element 4 |
| 10 | 17.332 | d10 | air | asphere |
| 11 | infinity | 0.65 | air | stop |
| 12 | 6.16 | 6 | 1.7545 / 51.57 | element 5 |
| 13 | -6.615 | 0.01 | 1.514 / 42.83 | element 6 |
| 14 | -6.615 | 0.969 | 1.84666 / 23.82 | element 7 |
| 15 | 29.536 | d15 | air | asphere |
| 16 | -31.13 | 4.2 | 1.5251 / 56.38 | element 8, asphere |
| 17 | -5.934 | d17 | air | asphere |
| 18 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.1455958E-04 | -3.3371789E-07 | 1.6291474E-08 | -2.2174114E-08 | 1.7243267E-07 |
| 8 | 0 | 1.1930738E-04 | -4.1125994E-05 | 9.3638465E-07 | -2.2174114E-08 | 1.7243267E-07 |
| 10 | 0 | -6.2127445E-05 | 1.4433401E-05 | -2.3787289E-07 | 0 | 1.7243267E-07 |
| 15 | 0 | 1.5502859E-03 | 4.773883E-05 | 4.2055482E-06 | 0 | 1.7243267E-07 |
| 16 | 0 | -1.7058224E-03 | 7.6334079E-05 | -1.4552475E-05 | 0 | 6.9411194E-07 |
| 17 | 0 | 8.8231293E-05 | -1.8063594E-05 | 7.0394395E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 17 is printed as 5.934 and taken as -5.934. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

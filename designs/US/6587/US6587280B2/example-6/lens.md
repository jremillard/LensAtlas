# Zoom lens for a video camera, 10 elements, 1 to 9.68 mm, f/1.66 to 2.91

- lens: US6587280B2/example-6
- source: US6587280B2
- example: EXAMPLE 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.68
- f_number: 1.66 to 2.91
- half_field_deg: 28.25 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a video camera with a range of nearly ten to one. 10 elements, 2 aspheric
surfaces. The plate at the end stands for the filters in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 28.25 | 0.12 | 1.56 | 0.31 | 1.06 | 1.07 | 0.1227 |
| 2 | 1.88 | not given | not given | 1.17 | 0.48 | 0.87 | 0.71 | 1.43 | 0.1071 |
| 3 | 9.68 | 2.91 | 3.15 | 2.62 | 0.15 | 0.17 | 1.32 | 0.82 | 0.1173 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.331 | 0.19 | 1.846660 / 23.9 | element 1 |
| 2 | 3.495 | 0.88 | 1.696797 / 55.5 | element 2 |
| 3 | -48.032 | 0.04 | air |  |
| 4 | 3.109 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 7.827 | d5 | air |  |
| 6 | 6.781 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.799 | 0.42 | air |  |
| 8 | -1.219 | 0.17 | 1.583126 / 59.4 | element 5 |
| 9 | 1.219 | 0.35 | 1.846660 / 23.9 | element 6 |
| 10 | 27.743 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 1.261 | 0.89 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -3.036 | 0.04 | air | asphere |
| 14 | 1.978 | 0.13 | 1.922860 / 18.9 | element 8 |
| 15 | 1.192 | d15 | air |  |
| 16 | 2.549 | 0.74 | 1.654115 / 39.7 | element 9 |
| 17 | -1.181 | 0.12 | 1.846660 / 23.9 | element 10 |
| 18 | -3.237 | d18 | air |  |
| 19 | infinity | 0.38 | 1.516800 / 64.2 | filter or cover plate |
| 20 | infinity | 0.15 | 1.552320 / 63.4 | filter or cover plate |
| 21 | infinity | 0.18 | 1.556710 / 58.6 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -1.61884 | 2.09017E-02 | 7.98834E-03 | 1.7075E-03 | -1.5634E-03 |
| 13 | -8.84974 | 1.09873E-04 | 1.92843E-02 | -2.95958E-03 | -2.75818E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.014 | printed | lens table of EXAMPLE 6 in text.md |
| f_2 | focal length | position 2 | 1.88 | mm | 0.0263 | printed | lens table of EXAMPLE 6 in text.md |
| f_3 | focal length | position 3 | 9.68 | mm | 0.1355 | printed | lens table of EXAMPLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -1.56340E+03 for A10 of surface 12. It is -1.56340E-03: with the printed number
  no ray gets through the lens, with this one the light is sharp on the axis and over the field.
- The patent gives all lengths for a focal length of 1 at the wide-angle end, with two or three
  decimals. So the calculated focal lengths differ from the printed ones by up to 1.3 percent.
- The patent does not print the distance of the image. The last thickness is calculated: 0.123,
  0.107, 0.117 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

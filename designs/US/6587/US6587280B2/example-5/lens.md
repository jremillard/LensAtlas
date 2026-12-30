# Zoom lens for a video camera, 10 elements, 1 to 9.69 mm, f/1.66 to 2.96

- lens: US6587280B2/example-5
- source: US6587280B2
- example: EXAMPLE 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.69
- f_number: 1.66 to 2.96
- half_field_deg: 28.25 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a video camera with a range of nearly ten to one. 10 elements, 3 aspheric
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
| 1 | 1 | 1.66 | 28.25 | 0.12 | 1.45 | 0.3 | 1.09 | 1.19 | 0.2198 |
| 2 | 1.85 | not given | not given | 1.21 | 0.53 | 0.72 | 0.74 | 1.55 | 0.2116 |
| 3 | 9.69 | 2.96 | 3.15 | 2.82 | 0.15 | 0.17 | 1.36 | 0.93 | 0.197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.738 | 0.19 | 1.846660 / 23.9 | element 1 |
| 2 | 3.634 | 0.87 | 1.696797 / 55.5 | element 2 |
| 3 | -33.635 | 0.04 | air |  |
| 4 | 3.274 | 0.56 | 1.696797 / 55.5 | element 3 |
| 5 | 7.781 | d5 | air |  |
| 6 | 6.963 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.82 | 0.42 | air |  |
| 8 | -1.206 | 0.17 | 1.583126 / 59.4 | element 5 |
| 9 | 1.206 | 0.35 | 1.846660 / 23.9 | element 6 |
| 10 | 18.707 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 1.31 | 0.82 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -3.84 | 0.04 | air | asphere |
| 14 | 1.998 | 0.13 | 1.922860 / 18.9 | element 8 |
| 15 | 1.311 | d15 | air |  |
| 16 | 2.607 | 0.56 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.887 | 0.12 | 1.922860 / 18.9 | element 10 |
| 18 | -2.869 | d18 | air |  |
| 19 | infinity | 0.38 | 1.516800 / 64.2 | filter or cover plate |
| 20 | infinity | 0.15 | 1.552320 / 63.4 | filter or cover plate |
| 21 | infinity | 0.18 | 1.556710 / 58.6 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -1.63873 | 1.80363E-02 | 1.10421E-02 | 5.0564E-03 | 3.54063E-03 | 0 |
| 13 | -8.38054 | 3.86287E-03 | 1.7956E-02 | 1.25788E-02 | -1.48101E-03 | 0 |
| 16 | -9.78315 | 3.45232E-02 | -3.08742E-02 | 2.43287E-02 | -6.68163E-02 | 5.81092E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.014 | printed | lens table of EXAMPLE 5 in text.md |
| f_2 | focal length | position 2 | 1.85 | mm | 0.0259 | printed | lens table of EXAMPLE 5 in text.md |
| f_3 | focal length | position 3 | 9.69 | mm | 0.1357 | printed | lens table of EXAMPLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 3.54063E+03 for A10 of surface 12. It is 3.54063E-03: with the printed number no
  ray gets through the lens, with this one the light is sharp on the axis and over the field.
- The patent gives all lengths for a focal length of 1 at the wide-angle end, with two or three
  decimals. So the calculated focal lengths differ from the printed ones by up to 1.3 percent.
- The patent does not print the distance of the image. The last thickness is calculated: 0.220,
  0.212, 0.197 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

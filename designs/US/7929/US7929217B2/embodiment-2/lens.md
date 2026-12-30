# Projection lens, five elements

- lens: US7929217B2/embodiment-2
- source: US7929217B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.1066
- f_number: 1.9792
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

Small projection lens for a single display panel with a prism, five elements, three of them with
aspheric faces. By Hon Hai Precision Industry Co., Ltd., from the patent "Projection lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.21465 | 0.8 | 1.531 / 55.75 | element 1, asphere |
| 2 | 6.656578 | 2.896506 | air | asphere |
| 3 | 5.142262 | 4.176975 | 1.585 / 29.91 | element 2, asphere |
| 4 | 6.78623 | 1.288012 | air | asphere |
| 5 | infinity | 1.998246 | air | stop |
| 6 | -4.48536 | 1.523313 | 1.805 / 25.43 | element 3 |
| 7 | 17.12449 | 3.274008 | 1.804 / 46.57 | cemented, element 4 |
| 8 | -7.61581 | 0.2 | air |  |
| 9 | 11.11574 | 5.478731 | 1.531 / 55.75 | element 5, asphere |
| 10 | -9.80452 | 2 | air | asphere |
| 11 | infinity | 9 | 1.569 / 56.13 | plane plate |
| 12 | infinity | 1.5 | air |  |
| 13 | infinity | 0.65 | 1.507 / 63.35 | plane plate |
| 14 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.326906 | 4.13E-06 | -2.9E-06 | 3.64E-08 | -1.01E-09 | 2.36E-12 |
| 2 | -0.60578 | -4E-04 | -6.28E-06 | 1.15E-07 | -1.16E-09 | -1.75E-11 |
| 3 | -0.17578 | -4E-04 | -5.47E-06 | 1.77E-07 | -8.86E-11 | 5.08E-10 |
| 4 | 1.239063 | 1.77E-04 | -4.3E-05 | 3.77E-06 | 9.94E-07 | -8.04E-08 |
| 9 | -0.25807 | -1.5E-04 | 8.3E-07 | -9.99E-09 | 2.16E-11 | 2E-13 |
| 10 | -0.91936 | 2.37E-04 | -1.23E-06 | 8.54E-09 | -6.88E-11 | 3.63E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 10.1066 | mm | 0.03 | printed | Embodiment 2, tables 3 and 4 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.21 | mm | 0.12 | printed | Embodiment 2, tables 3 and 4 in text.md |
| f5 | focal length of element 5 |  | 10.788 | mm | 0.01 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the aspheric tables name the surfaces 12, 14, 42, 44, 52, 54. The terms of 42
  and 44, the cemented glass lens, belong to 22 and 24, the second lens, which is of plastic. As
  printed the picture is blurred by 1 mm; with the terms on the second lens it is sharp to 0.03 mm
  over most of the field.
- Surface numbers of the patent: 12, 14, 22, 24, 60, 32, 34, 44, 52, 54, 72, 74, 82, 84; 60 is the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

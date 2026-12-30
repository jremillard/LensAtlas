# Projection lens, five elements

- lens: US7929217B2/embodiment-1
- source: US7929217B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.108
- f_number: 1.9618
- half_field_deg: 27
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
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.845876 | 0.831851 | 1.531 / 55.75 | element 1, asphere |
| 2 | 4.868682 | 1.196053 | air | asphere |
| 3 | 4.968513 | 3.004715 | 1.607 / 26.65 | element 2, asphere |
| 4 | 5.91039 | 1.013895 | air | asphere |
| 5 | infinity | 2.389371 | air | stop |
| 6 | -3.97193 | 0.8 | 1.847 / 23.78 | element 3 |
| 7 | 23.51483 | 2.958428 | 1.883 / 40.77 | cemented, element 4 |
| 8 | -7.16358 | 0.2 | air |  |
| 9 | 12.9186 | 4.605687 | 1.531 / 55.75 | element 5, asphere |
| 10 | -7.29386 | 2 | air | asphere |
| 11 | infinity | 9 | 1.569 / 56.13 | plane plate |
| 12 | infinity | 2 | air |  |
| 13 | infinity | 0.65 | 1.507 / 63.65 | plane plate |
| 14 | infinity | 0.215649 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.320546 | 5.38E-04 | 1.3E-06 | 7.85E-07 | -2.12E-08 | 4.55E-10 |
| 2 | -0.25643 | 4.54E-05 | 1.75E-05 | -2.14E-07 | 1.35E-07 | -4.38E-09 |
| 3 | -0.19766 | -4.1E-04 | -1.4E-05 | 3.87E-06 | -1.43E-07 | 4.25E-09 |
| 4 | 1.155419 | 1.6E-05 | -1E-04 | 2.43E-05 | 5.66E-07 | -2.11E-07 |
| 9 | -0.63995 | -2.4E-04 | 3.92E-06 | -3.03E-08 | -1.22E-10 | 1.59E-12 |
| 10 | -0.87795 | 2.21E-04 | -1.12E-06 | 3.39E-08 | 2.82E-10 | -1.04E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 10.108 | mm | 0.03 | printed | Embodiment 1, tables 1 and 2 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.215649 | mm | 0.12 | printed | Embodiment 1, tables 1 and 2 in text.md |
| f5 | focal length of element 5 |  | 9.53 | mm | 0.01 | printed | Embodiment 1, tables 1 and 2 in text.md |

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

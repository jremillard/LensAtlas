# Zoom lens for a digital camera, 4.85-14.56 mm, embodiment 1, example 1

- lens: US6853498B2/embodiment-1-example-1
- source: US6853498B2
- example: Embodiment 1, example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 14.56
- half_field_deg: 31.65 to 10.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 7 elements and 6
aspheric surfaces. The focal length is 4.85 to 14.56 mm, with a half field of 31.65 to 10.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.85 | 31.65 | 17 | 4.2 | 2.59 | 0.8 |
| 2 | 9.7178 | 15.85 | 6.2 | 9.21 | 2.1 | 0.8 |
| 3 | 14.56 | 10.55 | 2.5 | 13.82 | 1.9 | 0.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.789 | 0.8 | 1.63135 / 61.4 | element 1 |
| 2 | 5.449 | 1.56 | air |  |
| 3 | 16.102 | 1.82 | 1.684 / 31.3 | element 2, asphere |
| 4 | infinity | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.69 | 3.3 | 1.61369 / 60.7 | element 3 |
| 7 | -7.711 | 0.1 | air |  |
| 8 | -8.291 | 1.25 | 1.684 / 31.3 | element 4, asphere |
| 9 | 13.609 | d9 | air | asphere |
| 10 | -5.897 | 1.43 | 1.58303 / 59 | element 5, asphere |
| 11 | -4.579 | d11 | air | asphere |
| 12 | infinity | 1.13 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 9.929459 | -4.76551E-05 | -1.71517E-05 | 1.52764E-06 | -5.03541E-08 |
| 4 | 0 | -3.02111E-04 | -1.60862E-05 | 1.35042E-06 | -4.78513E-08 |
| 8 | 1.034274 | -3.77288E-04 | 1.30637E-05 | -6.1098E-08 | -1.86447E-07 |
| 9 | 26.83951 | 1.13742E-03 | 7.11799E-07 | 1.85091E-05 | -4.17753E-06 |
| 10 | -0.362413 | -1.42794E-04 | 1.95844E-05 | 3.84404E-05 | -1.94193E-06 |
| 11 | -4.8569 | -4.44994E-03 | 3.58815E-04 | -2.46853E-06 | 1.67076E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | Embodiment 1, example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.8 | mm | 0.05 | printed | Embodiment 1, example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.8 | mm | 0.05 | printed | Embodiment 1, example 1 in text.md |
| f_3 | focal length | position 3 | 14.56 | mm | 0.0582 | printed | Embodiment 1, example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.8 | mm | 0.05 | printed | Embodiment 1, example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 is printed with the radius 4952.316 and K = -0.12e+28. With such a constant the base
  curve is flat, so it is entered as a plane; only the aspheric terms remain. The focal lengths then
  follow as well.
- The F-number is not printed for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens for a digital camera, 4.9-9.91 mm, embodiment 1, example 2

- lens: US6853498B2/embodiment-1-example-2
- source: US6853498B2
- example: Embodiment 1, example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.9 to 9.91
- half_field_deg: 31.2 to 15.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 7 elements and 5
aspheric surfaces. The focal length is 4.9 to 9.91 mm, with a half field of 31.2 to 15.65 degrees.
The table gives 3 positions.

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
| 1 | 4.9 | 31.2 | 17.01 | 4.15 | 2.3 | 0.53 |
| 2 | 7.7103 | 20.1 | 8.01 | 6.05 | 2.88 | 0.53 |
| 3 | 9.91 | 15.65 | 5.04 | 8.79 | 2.14 | 0.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.441 | 0.8 | 1.62041 / 60.3 | element 1 |
| 2 | 5.827 | 1.55 | air |  |
| 3 | 59.089 | 2.4 | 1.607 / 27.6 | element 2, asphere |
| 4 | -26.514 | d4 | air | asphere |
| 5 | infinity | 1.1 | air | stop |
| 6 | 4.815 | 3.3 | 1.60311 / 60.7 | element 3 |
| 7 | -10.018 | 0.23 | air |  |
| 8 | -8.713 | 1.2 | 1.607 / 27.6 | element 4 |
| 9 | 15.985 | d9 | air | asphere |
| 10 | -6.7 | 1.22 | 1.5247 / 56.2 | element 5, asphere |
| 11 | -5.029 | d11 | air | asphere |
| 12 | infinity | 1.13 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | 1.33 | air |  |
| 14 | infinity | 0.8 | 1.5168 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 165.74698 | 7.15252E-04 | -2.59764E-05 | 1.55316E-06 | -4.74677E-08 |
| 4 | -95.034438 | -3.84874E-04 | 6.76731E-06 | -1.85846E-07 | -1.62344E-08 |
| 9 | 43.188524 | 1.75293E-03 | -2.41048E-04 | 8.51421E-05 | -1.33531E-05 |
| 10 | 2.30074 | -1.17897E-03 | -1.61996E-04 | 8.03407E-06 | 2.0527E-06 |
| 11 | -8.036806 | -7.85501E-03 | 5.8678E-04 | -5.9076E-05 | 3.36693E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.0196 | printed | Embodiment 1, example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.53 | mm | 0.05 | printed | Embodiment 1, example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.53 | mm | 0.05 | printed | Embodiment 1, example 2 in text.md |
| f_3 | focal length | position 3 | 9.91 | mm | 0.0396 | printed | Embodiment 1, example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.53 | mm | 0.05 | printed | Embodiment 1, example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is not printed for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.

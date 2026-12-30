# Zoom lens for a digital camera, 4.2-7.8 mm, embodiment 1, example 3

- lens: US6853498B2/embodiment-1-example-3
- source: US6853498B2
- example: Embodiment 1, example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 7.8
- half_field_deg: 28.95 to 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 7 elements and 6
aspheric surfaces. The focal length is 4.2 to 7.8 mm, with a half field of 28.95 to 15.7 degrees.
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
| 1 | 4.2 | 28.95 | 9.6 | 3.2 | 1.9 | 0.8 |
| 2 | 5.9987 | 20.4 | 5 | 4.65 | 1.94 | 0.8 |
| 3 | 7.8 | 15.7 | 2.7 | 6.6 | 1.5 | 0.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 241.656 | 0.7 | 1.62041 / 61.4 | element 1 |
| 2 | 4.005 | 1.31 | air |  |
| 3 | 19.908 | 1.77 | 1.607 / 27.6 | element 2, asphere |
| 4 | -48.877 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 3.461 | 2.28 | 1.62041 / 61.4 | element 3 |
| 7 | -8.011 | 0.105 | air |  |
| 8 | -7.354 | 0.83 | 1.607 / 27.6 | element 4, asphere |
| 9 | 9.56 | d9 | air | asphere |
| 10 | -115.845 | 1.24 | 1.5247 / 56.2 | element 5, asphere |
| 11 | -12.632 | d11 | air | asphere |
| 12 | infinity | 0.48 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 11.760782 | 9.93564E-04 | -1.41087E-04 | 1.57424E-05 | -7.51692E-07 |
| 4 | -6.633252 | -9.54146E-05 | -1.78966E-04 | 1.75543E-05 | -1.10486E-06 |
| 8 | -1.840994 | 7.55901E-04 | -1.68083E-04 | -6.37654E-05 | 1.35175E-05 |
| 9 | 27.356347 | 5.64702E-03 | -2.56636E-04 | 1.03222E-04 | -8.79959E-05 |
| 10 | -7730.317375 | 2.05234E-04 | -7.26223E-04 | 1.25951E-05 | 1.25507E-05 |
| 11 | -159.156305 | -5.01327E-03 | 1.35939E-03 | -3.59596E-04 | 3.73875E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.0168 | printed | Embodiment 1, example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.8 | mm | 0.05 | printed | Embodiment 1, example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.8 | mm | 0.05 | printed | Embodiment 1, example 3 in text.md |
| f_3 | focal length | position 3 | 7.8 | mm | 0.0312 | printed | Embodiment 1, example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.8 | mm | 0.05 | printed | Embodiment 1, example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is not printed for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.

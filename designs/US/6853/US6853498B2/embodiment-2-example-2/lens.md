# Zoom lens for a digital camera, 5.1-14.76 mm, embodiment 2, example 2

- lens: US6853498B2/embodiment-2-example-2
- source: US6853498B2
- example: Embodiment 2, example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.76
- f_number: 2.87 to 5.09
- half_field_deg: 30.115 to 10.965
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 5.1 to 14.76 mm at f/2.87 to 5.09, with a half field of
30.115 to 10.965 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.87 | 30.115 | 15.197 | 4.914 | 2.701 | 1.000048 |
| 2 | 9.71 | 3.98 | 16.485 | 6.244 | 11.173 | 1.926 | 1.000048 |
| 3 | 14.76 | 5.09 | 10.965 | 2.263 | 16.599 | 2.148 | 1.000048 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.086 | 1.2 | 1.8061 / 40.74 | element 1, asphere |
| 2 | 5.076 | 1.45 | air | asphere |
| 3 | 9.205 | 2 | 1.8052 / 25.46 | element 2 |
| 4 | 150.926 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 4.456 | 2.11 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -14.915 | 0.08 | air | asphere |
| 8 | 8.031 | 0.74 | 1.8467 / 23.78 | element 4 |
| 9 | 3.104 | d9 | air |  |
| 10 | 18.464 | 1.57 | 1.5168 / 64.2 | element 5 |
| 11 | -18.464 | d11 | air |  |
| 12 | infinity | 2 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.49183E-04 | -4.66999E-06 | 9.97049E-08 | -1.47116E-09 |
| 2 | -0.763131 | 1.80018E-04 | -2.05581E-06 | 1.30438E-07 | -8.43422E-09 |
| 6 | -1.654745 | 8.70252E-04 | -1.76186E-04 | 1.14168E-05 | -2.43845E-06 |
| 7 | -7.452787 | -1.46634E-04 | -2.11278E-04 | 4.98829E-06 | -1.11244E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Embodiment 2, example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.000048 | mm | 0.05 | printed | Embodiment 2, example 2 in text.md |
| f_2 | focal length | position 2 | 9.71 | mm | 0.0388 | printed | Embodiment 2, example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.000048 | mm | 0.05 | printed | Embodiment 2, example 2 in text.md |
| f_3 | focal length | position 3 | 14.76 | mm | 0.059 | printed | Embodiment 2, example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.000048 | mm | 0.05 | printed | Embodiment 2, example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `A6` of surface 7 is printed as -0.211278E-05 and was read as -0.211278E-03: with the printed
  exponent the rays at the edge of the full aperture miss the focus by 4 to 14 mm, with the other
  they meet (examples 1 and 3 have -0.66E-04 and -0.22E-03 there).
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens, 6 elements, 7.9 mm, f/3

- lens: US7885009B2/example-14
- source: US7885009B2
- example: Table 14 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.9
- f_number: 3
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 6 elements and 2 aspheric surfaces. The focal length is 7.9 mm at f/3, with a half field of 30.8
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 890 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.618 | 0.75 | 1.8035 / 40.4 | element 1, asphere |
| 2 | 3.941 | 3.03 | air | asphere |
| 3 | -172.649 | 2.081 | 1.8467 / 23.8 | element 2 |
| 4 | -11.937 | 2.234 | air |  |
| 5 | infinity | 3.669 | air | stop |
| 6 | -11.097 | 1.742 | 1.8 / 29.8 | element 3 |
| 7 | -7.338 | 3.003 | air |  |
| 8 | -149.682 | 0.75 | 1.8467 / 23.8 | element 4 |
| 9 | 8.873 | 3.674 | 1.497 / 81.5 | element 5 |
| 10 | -12.026 | 4.889 | air |  |
| 11 | 17.335 | 3.808 | 1.713 / 53.9 | element 6 |
| 12 | -46.158 | 0.994 | air |  |
| 13 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 14 | infinity | 0.01445612 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -5.4337E-03 | 5.6526E-03 | -9.7086E-04 | -4.7799E-04 | 1.0731E-04 | 5.2504E-05 | -1.0431E-05 | -3.5676E-06 | 3.0675E-07 | 2.0881E-07 | 1.0748E-08 | -1.4097E-08 | 1.3345E-09 | 0 | -3.707E-27 | -4.6588E-29 | -4.6588E-31 |
| 2 | -1 | -1.4025E-03 | -4.7886E-03 | 1.564E-02 | -1.1623E-02 | 3.1116E-03 | 2.6686E-04 | -2.0116E-04 | -3.4798E-05 | 1.5997E-05 | 2.7001E-06 | -1.3161E-06 | 1.105E-07 | 0 | -6.0386E-25 | -4.6588E-27 | -4.6588E-29 | -4.6588E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9 | mm | 0.0316 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 5 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

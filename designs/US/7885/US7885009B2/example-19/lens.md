# Projection lens, 7 elements, 6.4 mm, f/3

- lens: US7885009B2/example-19
- source: US7885009B2
- example: Table 19 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.4
- f_number: 3
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 7 elements and 2 aspheric surfaces. The focal length is 6.4 mm at f/3, with a half field of 36.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 712 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.594 | 0.65 | 1.7859 / 44.2 | element 1 |
| 2 | 4.352 | 1.675 | air |  |
| 3 | 29.643 | 0.75 | 1.8061 / 40.9 | element 2, asphere |
| 4 | 5.495 | 0.557 | air | asphere |
| 5 | 16.773 | 5.077 | 1.699 / 30.1 | element 3 |
| 6 | -10.786 | 2.017 | air |  |
| 7 | infinity | 2.4 | air | stop |
| 8 | infinity | 0.691 | air |  |
| 9 | -25.343 | 4.984 | 1.834 / 37.2 | element 4 |
| 10 | -10.158 | 3.962 | air |  |
| 11 | infinity | 0.6 | 1.8467 / 23.8 | element 5 |
| 12 | 9.181 | 3.696 | 1.4875 / 70.2 | element 6 |
| 13 | -14.207 | 1.602 | air |  |
| 14 | 17.841 | 2.641 | 1.755 / 52.3 | element 7 |
| 15 | -65.1 | 1.071 | air |  |
| 16 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 17 | infinity | 1.5 | air |  |
| 18 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 19 | infinity | -0.0003002059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.6844E-04 | -6.5699E-05 | 2.554E-06 | -7.7769E-08 |
| 4 | 0 | -3.5489E-04 | -1.06E-04 | 5.361E-07 | -2.9771E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.0256 | printed | Table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 7 and 8, and does not say which one is the stop. Used is
  surface 7, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens, 5 elements, 6.4 mm, f/3

- lens: US7885009B2/example-8
- source: US7885009B2
- example: Table 8 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.4
- f_number: 3
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 5 elements and 4 aspheric surfaces. The focal length is 6.4 mm at f/3, with a half field of 36.4
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 712 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.282 | 1 | 1.5687 / 58.6 | element 1, asphere |
| 2 | 3.871 | 3.039 | air | asphere |
| 3 | 9.878 | 4.431 | 1.7283 / 28.5 | element 2 |
| 4 | -13.691 | 1.107 | air |  |
| 5 | infinity | 1.935 | air | stop |
| 6 | -32.17 | 2.884 | 1.8467 / 23.8 | element 3 |
| 7 | 8.622 | 3.506 | 1.497 / 81.5 | element 4 |
| 8 | -9.63 | 3.356 | air |  |
| 9 | 20.777 | 4.249 | 1.5687 / 58.6 | element 5, asphere |
| 10 | -9.474 | 0.944 | air | asphere |
| 11 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 12 | infinity | 0.01292603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 7.2134E-03 | 5.0189E-05 | -6.2914E-04 | 3.8302E-04 | -9.7742E-05 | -1.8169E-05 | 9.3853E-06 | 6.892E-07 | -3.0041E-07 | -9.844E-08 | 1.0111E-08 | 6.3934E-09 | -9.2132E-10 | -1.9609E-24 | -6.3418E-25 | -7.3302E-27 | -7.2763E-29 | -7.2763E-31 |
| 2 | -1 | 1.6354E-02 | -1.5431E-02 | 1.5172E-02 | -7.8508E-03 | 1.9537E-03 | -3.9272E-05 | -7.7878E-05 | -1.3784E-06 | 9.149E-06 | -3.6329E-06 | 1.0247E-06 | -1.3269E-07 | 7.5887E-22 | -3.5237E-22 | -7.001E-25 | -7.2763E-27 | -7.2763E-29 | -7.2763E-31 |
| 9 | -1 | 1.8502E-03 | -2.9779E-04 | -4.3158E-04 | 1.7281E-04 | -3.835E-06 | -5.5181E-06 | -6.2965E-08 | 1.0067E-07 | 2.2388E-08 | 2.5782E-10 | -6.5454E-10 | -1.2925E-10 | 6.0275E-12 | 5.5646E-12 | -4.8643E-13 | 3.354E-24 | 7.0703E-30 | -9.331E-31 |
| 10 | -1 | 1.8419E-03 | -5.4729E-04 | 2.5258E-04 | -1.437E-04 | 3.9651E-05 | -1.8376E-06 | -4.4841E-07 | -3.3491E-08 | -3.9143E-09 | 2.1208E-09 | 5.7654E-10 | 1.3104E-11 | -1.5755E-11 | -3.123E-12 | 4.9574E-13 | 2.2098E-58 | -1.1834E-30 | -6.0605E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.0256 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 5 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

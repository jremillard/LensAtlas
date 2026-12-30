# Projection lens, 4 elements, 9.9 mm, f/2.51

- lens: US7885009B2/example-3
- source: US7885009B2
- example: Table 3 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.9
- f_number: 2.51
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 4 elements and 2 aspheric surfaces. The focal length is 9.9 mm at f/2.51, with a half field of
22.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.056 | 1.46 | 1.8467 / 23.8 | element 1 |
| 2 | -35.362 | 0.9 | air |  |
| 3 | infinity | 2.82 | air | stop |
| 4 | infinity | 2.09 | air |  |
| 5 | -4.332 | 0.6 | 1.8467 / 23.8 | element 2 |
| 6 | 68.788 | 0.39 | air |  |
| 7 | -19.133 | 2.97 | 1.7725 / 49.6 | element 3 |
| 8 | -5.213 | 0.1 | air |  |
| 9 | 14.091 | 3.21 | 1.6935 / 53.2 | element 4, asphere |
| 10 | -18.318 | 1.71 | air | asphere |
| 11 | infinity | 12 | 1.7725 / 49.6 | glass block or cover glass |
| 12 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 13 | infinity | -0.003892816 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.5704E-04 | -2.031E-05 | 6.7153E-07 | -6.0498E-09 |
| 10 | 0 | -8.9793E-05 | -2.0432E-05 | 5.4839E-07 | -4.3011E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.9 | mm | 0.0396 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 3 and 4, and does not say which one is the stop. Used is
  surface 3, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.

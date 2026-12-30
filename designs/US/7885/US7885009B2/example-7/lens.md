# Projection lens, 5 elements, 7.8 mm, f/3

- lens: US7885009B2/example-7
- source: US7885009B2
- example: Table 7 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.8
- f_number: 3
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 5 elements and 2 aspheric surfaces. The focal length is 7.8 mm at f/3, with a half field of 31
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 900 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.291 | 0.8 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 4.399 | 4.706 | air | asphere |
| 3 | 12.074 | 1.66 | 1.8 / 29.8 | element 2 |
| 4 | -35.988 | 4.188 | air |  |
| 5 | infinity | 5.366 | air | stop |
| 6 | -35.656 | 0.6 | 1.8467 / 23.8 | element 3 |
| 7 | 8.863 | 3.512 | 1.4875 / 70.2 | element 4 |
| 8 | -9.287 | 1.049 | air |  |
| 9 | 16.769 | 3.107 | 1.804 / 46.6 | element 5 |
| 10 | -29.533 | 3.219 | air |  |
| 11 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 12 | infinity | -0.001505347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.8389E-04 | -3.4706E-05 | 5.8161E-07 | -5.3789E-09 |
| 2 | 0 | -4.967E-05 | -7.8966E-05 | 3.5963E-07 | -2.2732E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.8 | mm | 0.035 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 5 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

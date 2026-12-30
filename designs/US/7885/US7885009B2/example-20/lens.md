# Projection lens, 7 elements, 4.8 mm, f/2.5

- lens: US7885009B2/example-20
- source: US7885009B2
- example: Table 20 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.8
- f_number: 2.5
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 7 elements and 2 aspheric surfaces. The focal length is 4.8 mm at f/2.5, with a half field of
43.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 150 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.938 | 0.65 | 1.816 / 46.6 | element 1 |
| 2 | 4.534 | 1.122 | air |  |
| 3 | 8.892 | 0.75 | 1.834 / 37.2 | element 2, asphere |
| 4 | 4.091 | 2.005 | air | asphere |
| 5 | -1003.332 | 4.742 | 1.9037 / 31.3 | element 3 |
| 6 | -8.889 | 1.936 | air |  |
| 7 | infinity | 2.925 | air | stop |
| 8 | -34.416 | 1.662 | 1.883 / 40.8 | element 4 |
| 9 | -9.555 | 1.479 | air |  |
| 10 | 77.78 | 0.6 | 1.8467 / 23.8 | element 5 |
| 11 | 5.696 | 2.945 | 1.497 / 81.5 | element 6 |
| 12 | -10.401 | 4.769 | air |  |
| 13 | 13.645 | 2.582 | 1.8348 / 42.7 | element 7 |
| 14 | -67.435 | 4.373 | air |  |
| 15 | infinity | 0.001493345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.0854E-03 | -4.9964E-04 | 2.1028E-05 | -5.0122E-07 |
| 4 | 0 | 6.1793E-03 | -8.088E-04 | 2.1413E-05 | -7.9539E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.0192 | printed | Table 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 7 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

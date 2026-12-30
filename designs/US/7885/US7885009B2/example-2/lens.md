# Projection lens, 4 elements, 5.9 mm, f/2.51

- lens: US7885009B2/example-2
- source: US7885009B2
- example: Table 2 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.9
- f_number: 2.51
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 4 elements and 2 aspheric surfaces. The focal length is 5.9 mm at f/2.51, with a half field of
30.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 160 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.052 | 1.398 | 1.9037 / 31.3 | element 1 |
| 2 | -25.369 | 0.45 | air |  |
| 3 | infinity | 0.786 | air | stop |
| 4 | infinity | 1.524 | air |  |
| 5 | -2.912 | 0.6 | 1.8467 / 23.8 | element 2 |
| 6 | -106.271 | 0.099 | air |  |
| 7 | -40.124 | 2.745 | 1.7292 / 54.7 | element 3 |
| 8 | -3.869 | 0.1 | air |  |
| 9 | 7.115 | 2.896 | 1.7292 / 54.7 | element 4, asphere |
| 10 | -51.845 | 5.286 | air | asphere |
| 11 | infinity | -0.0008774937 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.5316E-04 | -4.1082E-05 | 7.8541E-07 | 2.1112E-08 |
| 10 | 0 | 1.8052E-03 | -7.7546E-05 | 9.3483E-07 | 7.3722E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.0236 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 3 and 4, and does not say which one is the stop. Used is
  surface 3, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.

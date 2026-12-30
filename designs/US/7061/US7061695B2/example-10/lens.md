# Camera lens, 3 elements, 6 mm, f/2.8

- lens: US7061695B2/example-10
- source: US7061695B2
- example: Table 10 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 6 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.88232 | 1.312 | 1.53 / 55.9 | element 1 |
| 3 | 6.47514 | 0.173 | air | asphere |
| 4 | infinity | 0.076 | air |  |
| 5 | infinity | 0.834 | air |  |
| 6 | -1.26752 | 0.79 | 1.583 / 30.1 | element 2, asphere |
| 7 | -1.82725 | -0.367 | air | asphere |
| 8 | infinity | 0.463 | air |  |
| 9 | 9.20618 | 2.022 | 1.53 / 55.9 | element 3 |
| 10 | 11.13405 | 1.453 | air | asphere |
| 11 | infinity | 0.3 | 1.523 / 58.6 | plate |
| 12 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 19.20642 | -7.0615316E-03 | -4.9871689E-03 | -5.0968902E-03 | -1.5398137E-03 | 0 | 0 | 0 |
| 6 | 0 | 2.8273501E-02 | 4.3970671E-02 | -1.3390053E-01 | 2.6369506E-01 | -2.1986646E-01 | 6.1393227E-02 | 0 |
| 7 | 0 | 4.4335164E-02 | -2.864521E-03 | 1.571244E-02 | -6.3562225E-03 | 9.982486E-04 | 6.6647972E-06 | 0 |
| 10 | 0 | -1.2698182E-02 | 7.8047612E-04 | -7.4700454E-05 | 2.3005797E-06 | 5.1324328E-09 | 1.1217011E-09 | 9.3302613E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length only as "about 6 mm".
- The table was read by an AI from the text of the patent and traced before it was taken.

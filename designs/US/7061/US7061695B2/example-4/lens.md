# Camera lens, 3 elements, 5 mm, f/2.8

- lens: US7061695B2/example-4
- source: US7061695B2
- example: Table 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 5 mm at f/2.8.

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
| 1 | 1.359797 | 0.9992 | 1.53 / 55.9 | stop, asphere |
| 2 | 2.439054 | 0.2824 | air | asphere |
| 3 | infinity | 0.7366 | air |  |
| 4 | -1.103848 | 0.7315 | 1.59 / 30.8 | element 2, asphere |
| 5 | -1.60816 | 0.0791 | air | asphere |
| 6 | 4.776113 | 1.4501 | 1.53 / 55.9 | element 3 |
| 7 | 20.49335 | 1.2851 | air |  |
| 8 | infinity | 0.406 | 1.517 / 64.2 | plate |
| 9 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.201923 |
| 2 | 6.603307 |
| 4 | 0.1618255 |
| 5 | -0.3796216 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length only as "about 5 mm".
- The table was read by an AI from the text of the patent and traced before it was taken.

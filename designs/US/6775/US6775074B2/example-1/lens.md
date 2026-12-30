# Camera lens, 6 elements, 2.1 mm, f/2.8

- lens: US6775074B2/example-1
- source: US6775074B2
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image pickup lens, and image pickup system
using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 2.1 mm at f/2.8,
with a half field of 34 degrees.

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
- Half field: 34 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.6663 | 0.8 | 1.5254 / 56.25 | element 1, asphere |
| 2 | 2.7723 | 6 | air | asphere |
| 3 | 3.0653 | 1 | 1.58423 / 30.49 | element 2 |
| 4 | 7.2363 | 1.5 | air |  |
| 5 | infinity | 1.37 | air | stop |
| 6 | 3884.1391 | 0.7 | 1.68893 / 31.07 | element 3, asphere |
| 7 | 1.8 | 1.5 | 1.6935 / 53.34 | element 4 |
| 8 | -2.5864 | 0.5 | air |  |
| 9 | infinity | 0.8 | 1.51633 / 64.14 | element 5 |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.14 | element 6 |
| 12 | infinity | 1.194432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.3853E-17 | -7.5355E-12 | 5.5724E-06 |
| 2 | 0 | -5.1615E-09 | -1.5982E-11 | -1.9701E-05 |
| 6 | 0 | -1.5704E-02 | -3.5102E-03 | -1.2939E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0084 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

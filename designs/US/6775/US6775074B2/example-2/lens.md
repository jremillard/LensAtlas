# Camera lens, 6 elements, 3 mm, f/2.8

- lens: US6775074B2/example-2
- source: US6775074B2
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.8
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image pickup lens, and image pickup system
using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 3 mm at f/2.8, with
a half field of 25.7 degrees.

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
- Half field: 25.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.7557 | 0.8 | 1.5254 / 56.25 | element 1, asphere |
| 2 | 3.2988 | 6 | air | asphere |
| 3 | 3.1074 | 1 | 1.58144 / 40.75 | element 2 |
| 4 | 7.0244 | 2 | air |  |
| 5 | infinity | 1.5189 | air | stop |
| 6 | -66.1397 | 0.7 | 1.68893 / 31.07 | element 3, asphere |
| 7 | 1.8 | 1.5 | 1.6935 / 53.34 | element 4 |
| 8 | -2.7565 | 0.5 | air |  |
| 9 | infinity | 0.8 | 1.51633 / 64.14 | element 5 |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.14 | element 6 |
| 12 | infinity | 1.188818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.1316E-03 | -2.6074E-04 | 1.8543E-05 |
| 2 | 0 | -3.9941E-03 | -5.2445E-04 | 1.4191E-05 |
| 6 | 0 | -1.6175E-02 | -8.5626E-04 | 1.1676E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

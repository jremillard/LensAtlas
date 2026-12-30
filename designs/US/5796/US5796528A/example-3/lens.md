# Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 3

- lens: US5796528A/example-3
- source: US5796528A
- example: Example 3 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.79
- half_field_deg: 30.22
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 1 aspheric surface. The focal length is 5.15 mm at f/2.79, with a half field of 30.22
degrees.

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
- Half field: 30.22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.4595 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 73.2856 | 0.25 | air |  |
| 3 | 8.3092 | 0.75 | 1.48749 / 70.21 | element 2 |
| 4 | 2.633 | 3.762 | air |  |
| 5 | infinity | 1.1 | air | stop |
| 6 | -7.4826 | 0.8 | 1.84666 / 23.78 | element 3 |
| 7 | 10 | 3.5 | 1.72916 / 54.68 | element 4 |
| 8 | -5.5677 | 0.15 | air |  |
| 9 | 10.1428 | 3.6 | 1.56384 / 60.7 | element 5, asphere |
| 10 | -8.6705 | 1.5 | air |  |
| 11 | infinity | 1.6 | 1.51633 / 64.15 | glass plate |
| 12 | infinity | 2.02 | 1.54771 / 62.84 | glass plate |
| 13 | infinity | 1.65 | air |  |
| 14 | infinity | 0.75 | 1.48749 / 70.21 | glass plate |
| 15 | infinity | 1.199893 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -5.5278E-04 | -2.0032E-05 | 2.1245E-06 | -8.0626E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 8.0626 x 10^-8 for A10 of surface 9. Example 6, which is the same lens, prints a
  minus sign, as example 2 does; the minus sign is used. The trace on the axis cannot tell them
  apart.
- Example 6 of the patent is the same lens with a little more or less space between the glass plates
  at the back.
- The table was read by an AI from the text of the patent and traced before it was taken.

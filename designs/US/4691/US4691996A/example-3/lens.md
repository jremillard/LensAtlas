# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4691996A/example-3
- source: US4691996A
- example: EXAMPLE 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Wide-angle photographic lens". It has 5
elements and 2 aspheric surfaces. The focal length is 100 mm at f/2.8, with a half field of 32.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.793 | 8.75 | 1.7725 / 49.6 | element 1 |
| 2 | 94.172 | 2.64 | air |  |
| 3 | -162.799 | 1.76 | 1.84666 / 23.7 | element 2 |
| 4 | 77.424 | 5.21 | air |  |
| 5 | 120.247 | 4.06 | 1.49176 / 57.5 | element 3, asphere |
| 6 | -471.604 | 0.59 | air |  |
| 7 | 1237.545 | 4.45 | 1.60342 / 38 | element 4 |
| 8 | -72.368 | 27.58 | air |  |
| 9 | -16.96 | 4.4 | 1.49176 / 57.5 | element 5, asphere |
| 10 | -29.27 | 34.42003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.206E-06 | 0 | 0 | 0 |
| 9 | -0.34 | 7.905E-07 | -3.253E-08 | 1.243E-10 | -2.831E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The constant k of the table is the conic constant itself: with it the images are sharp, with k - 1
  they are 10 to 40 times worse.
- The table was read by an AI from the text of the patent and traced before it was taken.

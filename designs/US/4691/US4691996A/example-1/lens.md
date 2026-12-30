# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4691996A/example-1
- source: US4691996A
- example: EXAMPLE 1 in text.md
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
| 1 | 29.435 | 9.38 | 1.63854 / 55.4 | element 1 |
| 2 | 106.194 | 2.72 | air |  |
| 3 | -223.048 | 1.76 | 1.84666 / 23.7 | element 2 |
| 4 | 72.963 | 5.22 | air |  |
| 5 | 61.141 | 4.16 | 1.49176 / 57.5 | element 3, asphere |
| 6 | 146.708 | 1.01 | air |  |
| 7 | -622.506 | 4.97 | 1.6727 / 32.2 | element 4 |
| 8 | -65.384 | 29.23 | air |  |
| 9 | -16.432 | 4.4 | 1.49176 / 57.5 | element 5, asphere |
| 10 | -29.184 | 30.64093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.339E-06 | 0 | 0 | 0 |
| 9 | -0.365 | 2.184E-06 | -1.427E-08 | 5.426E-11 | -9.581E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The constant k of the table is the conic constant itself: with it the images are sharp, with k - 1
  they are 10 to 40 times worse.
- The table was read by an AI from the text of the patent and traced before it was taken.

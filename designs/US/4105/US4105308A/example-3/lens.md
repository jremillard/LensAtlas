# Plastic telephoto lens for an instant camera, 3 elements, 130.8 mm, f/9.2

- lens: US4105308A/example-3
- source: US4105308A
- example: Example 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.8
- f_number: 9.2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Polaroid Corporation from the patent "Aspheric plastic triplet". It has 3 elements
and 3 aspheric surfaces. The focal length is 130.8 mm at f/9.2, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.286 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.93057 | 5.4356 | 1.49 / 57.2 | element 1 |
| 2 | 1298.55544 | 0.9398 | air | asphere |
| 3 | -95.14182 | 1.778 | 1.59 / 30.8 | element 2, asphere |
| 4 | 16.93883 | 2.8702 | air | asphere |
| 5 | 38.96741 | 2.54 | 1.59 / 30.8 | element 3 |
| 6 | -129.28971 | 115.8478 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11285 | 8.37307E-06 | 1.04888E-08 | 6.38986E-11 | -2.64424E-12 |
| 3 | -5.2793 | 1.1531E-06 | 2.90117E-08 | 4.17062E-11 | 6.16814E-13 |
| 4 | -0.12882 | -2.72215E-06 | -2.80119E-07 | -1.1406E-09 | 7.25802E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.8 | mm | 0.8 | printed | Example 3 in text.md |
| back_focus | paraxial focus from the last lens surface |  | 115.9 | mm | 0.5 | printed | Example C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The patent prints the two indices with two decimals only (acrylic 1.49, polystyrene 1.59), so the
  focal length comes out about 0.5 % longer than printed.
- The space behind element 1 is for a far object; the lens is focused with element 1.
- The stop is the shutter, 0.090 inch behind surface 4.
- The conic constant 11285 of surface 2 belongs to a very long radius. It is printed twice.
- The table was read by an AI from the text of the patent and traced before it was taken.

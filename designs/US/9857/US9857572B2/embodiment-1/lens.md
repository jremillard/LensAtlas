# Projection lens, 6 elements, 16.735 mm, f/1.4

- lens: US9857572B2/embodiment-1
- source: US9857572B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.735
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Calin Technology from the patent "Fixed-focus projection lens". It has 6
elements with 4 aspheric surfaces. The focal length is 16.735 mm at f/1.4.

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
- Field: image heights up to 18.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.2502 | 2.67918 | 1.525279 / 55.95076 | asphere |
| 2 | 13.20725 | 27.03838 | air | asphere |
| 3 | 33.97213 | 4.225561 | 1.834 / 37.16049 |  |
| 4 | -187.736 | 10.93017 | air |  |
| 5 | infinity | 10.29608 | air | stop |
| 6 | -20.8406 | 3.720065 | 1.784723 / 25.68345 |  |
| 7 | 24.97922 | 7.16298 | 1.618 / 63.3335 |  |
| 8 | -58.5681 | 0.22863 | air |  |
| 9 | 52.27049 | 6.060089 | 1.772499 / 49.59837 |  |
| 10 | -42.2814 | 0.670936 | air |  |
| 11 | -1977.21 | 6.877584 | 1.525279 / 55.95076 | asphere |
| 12 | -29.4531 | 9.91922 | air | asphere |
| 13 | infinity | 25.75 | 1.5168 / 64.16734 | plane plate |
| 14 | infinity | 0.1 | air |  |
| 15 | infinity | 0.023972 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.2E-06 | -4.12E-08 | 1.96E-10 | -4.64E-13 | 4.57E-16 |
| 2 | -0.36145 | -1.48E-05 | -1.55E-07 | 3.73E-10 | -1.6E-12 | -1.62E-15 |
| 11 | 0 | -3.42E-05 | -4.3E-08 | -3.38E-10 | 1.48E-12 | -4.86E-15 |
| 12 | 0.374933 | -7.41E-06 | -3.11E-08 | -1.86E-10 | 7.99E-13 | -2.14E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.735 | mm | 0.167 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the table prints 18.95 mm as half of the effective aperture of the image source.
- Traced at full aperture for an object at infinity, the image is sharpest about 0.17 mm in front of
  the printed place, over the whole field.
- Table 2 (second embodiment) prints the same radii, distances and indices as this table but other
  focal lengths, so its own numbers are missing. It is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.

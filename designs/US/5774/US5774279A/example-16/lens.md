# Camera lens, 6 elements, 4.08 mm, f/2.8

- lens: US5774279A/example-16
- source: US5774279A
- example: Example 16 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2.8
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 6
elements and 3 aspheric surfaces. The focal length is 4.08 mm at f/2.8, with a half field of 31.2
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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.308 | 1.2 | 1.497 / 55.8 | element 1, asphere |
| 2 | 3.551 | 6 | air |  |
| 3 | 4.309 | 2.2 | 1.48749 / 70.2 | element 2 |
| 4 | 57.767 | 0.5 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 3.909 | 2.8 | 1.497 / 55.8 | element 3, asphere |
| 7 | -3.3 | 1 | 1.583 / 30 | element 4 |
| 8 | 104.311 | 1 | air | asphere |
| 9 | infinity | 1 | 1.51633 / 64.1 | element 5 |
| 10 | infinity | 0.01 | air |  |
| 11 | infinity | 0.8 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 2.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.16007E-03 | -9.16717E-05 | 7.47802E-06 | -2.24845E-07 |
| 6 | 0 | -1.09486E-03 | -1.56204E-04 | -6.53646E-06 | 0 |
| 8 | 0 | 7.25776E-03 | -5.41265E-04 | 4.91543E-04 | -9.86432E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | Example 16 in text.md |
| bf | paraxial focus from the last surface |  | 2.79 | mm | 0.02448 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

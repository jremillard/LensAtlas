# Camera lens, 7 elements, 3.8 mm, f/2.8

- lens: US5774279A/example-15
- source: US5774279A
- example: Example 15 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 7
elements and 3 aspheric surfaces. The focal length is 3.8 mm at f/2.8, with a half field of 36.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.448 | 1.2 | 1.492 / 57 | element 1, asphere |
| 2 | 6.258 | 2.5 | air |  |
| 3 | infinity | 1.7 | 1.492 / 57 | element 2 |
| 4 | infinity | 1 | air |  |
| 5 | -5.187 | 2 | 1.583 / 30 | element 3 |
| 6 | -4.11 | 2 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | 4.34 | 2.4 | 1.48749 / 70.2 | element 4 |
| 9 | -7.738 | 0.5 | air |  |
| 10 | -5.383 | 1.2 | 1.583 / 30 | element 5 |
| 11 | 4.082 | 0.3 | air |  |
| 12 | 5.054 | 2.6 | 1.492 / 57 | element 6 |
| 13 | -4.211 | 1 | air | asphere |
| 14 | infinity | 1 | 1.51633 / 64.1 | element 7 |
| 15 | infinity | 4.233322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.38244E-03 | -1.04222E-04 | 7.36781E-06 | -2.16626E-07 |
| 6 | 0 | 1.20923E-03 | 4.38173E-05 | -4.16684E-07 | 0 |
| 13 | 0 | 3.13264E-03 | 3.62625E-05 | 1.04597E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter behind the first lens is given as a plane plate.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 7 elements, 3.28 mm, f/2.5

- lens: US5774279A/example-13
- source: US5774279A
- example: Example 13 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.5
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 7
elements and 3 aspheric surfaces. The focal length is 3.28 mm at f/2.5, with a half field of 40.9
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
- Half field: 40.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.049 | 1.2 | 1.492 / 57 | element 1, asphere |
| 2 | 3.1 | 2.56 | air |  |
| 3 | infinity | 1.7 | 1.492 / 57 | element 2 |
| 4 | infinity | 1 | air |  |
| 5 | -3.666 | 2.5 | 1.492 / 57 | element 3 |
| 6 | -3.25 | 2.1 | air | asphere |
| 7 | infinity | 2.5 | air | stop |
| 8 | 6.4 | 2.4 | 1.60311 / 60.7 | element 4 |
| 9 | -6.4 | 0.5 | air |  |
| 10 | -5.031 | 1.2 | 1.583 / 30 | element 5 |
| 11 | 4.806 | 2.6 | 1.492 / 57 | element 6 |
| 12 | -4.401 | 1 | air | asphere |
| 13 | infinity | 1 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | 3.011172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.82853E-04 | -2.31874E-05 | -5.4779E-07 | 2.5554E-08 |
| 6 | 0 | 1.99625E-03 | 8.75142E-05 | 1.7348E-05 | 0 |
| 12 | 0 | 3.56447E-03 | -4.85901E-05 | 4.55959E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter behind the first lens is given as a plane plate.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 6 elements, 36.75 mm, f/3.5

- lens: US4830474A/example-8
- source: US4830474A
- example: Example 8 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.75
- f_number: 3.5
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 6 elements and 1 aspheric surface. The focal length is 36.75 mm at f/3.5, with a half field of
30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.53 | 2.86 | 1.7725 / 49.6 | element 1 |
| 2 | -122.7 | 0.8 | air |  |
| 3 | -33.25 | 1.4 | 1.62588 / 35.7 | element 2 |
| 4 | 24.59 | 1.92 | air |  |
| 5 | -28.26 | 3.03 | 1.81554 / 44.3 | element 3 |
| 6 | -19.51 | 1.77 | air |  |
| 7 | infinity | 3.34 | air | stop |
| 8 | 25.83 | 2.42 | 1.834 / 37.2 | element 4 |
| 9 | -51.61 | 1.18 | air |  |
| 10 | -22.88 | 1.47 | 1.69895 / 30.1 | element 5 |
| 11 | 29.28 | 2.18 | air |  |
| 12 | -20.22 | 3.08 | 1.7725 / 49.6 | element 6 |
| 13 | -14.42 | 26.96549 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 13 | 0 | -1.638E-03 | 7.976E-06 | -4.953E-08 | 7.254E-10 | -5.631E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.75 | mm | 0.147 | printed | Example 8 in text.md |
| f_front | focal length of surfaces 1 to 6, the lens without its auxiliary lens |  | 81.6 | mm | 0.4 | printed | Example 8 in text.md, f_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 6 are the master lens, which also works alone (longer focal length, f/5.6). The
  other surfaces are the auxiliary lens behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.

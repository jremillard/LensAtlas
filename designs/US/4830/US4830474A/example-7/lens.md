# Camera lens, 6 elements, 35.3 mm, f/3.5

- lens: US4830474A/example-7
- source: US4830474A
- example: Example 7 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.3
- f_number: 3.5
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 6 elements and 1 aspheric surface. The focal length is 35.3 mm at f/3.5, with a half field of
31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.47 | 2.83 | 1.804 / 46.6 | element 1 |
| 2 | -190.26 | 0.69 | air |  |
| 3 | -36.3 | 1.45 | 1.62588 / 35.7 | element 2 |
| 4 | 22.67 | 2.1 | air |  |
| 5 | -27.71 | 2.34 | 1.7725 / 49.6 | element 3 |
| 6 | -18.98 | 1.77 | air |  |
| 7 | infinity | 3.52 | air | stop |
| 8 | 24.47 | 2.4 | 1.834 / 37.2 | element 4 |
| 9 | -55.16 | 1.17 | air |  |
| 10 | -23.66 | 1.47 | 1.72825 / 28.5 | element 5 |
| 11 | 29.58 | 2.15 | air |  |
| 12 | -21.43 | 3.39 | 1.7725 / 49.6 | element 6 |
| 13 | -13.83 | 25.30148 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 13 | 0 | -1.866E-04 | 2.179E-05 | -3.875E-07 | 8.474E-09 | -5.425E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.3 | mm | 0.141 | printed | Example 7 in text.md |
| f_front | focal length of surfaces 1 to 6, the lens without its auxiliary lens |  | 82.4 | mm | 0.4 | printed | Example 7 in text.md, f_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 6 are the master lens, which also works alone (longer focal length, f/5.6). The
  other surfaces are the auxiliary lens behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.

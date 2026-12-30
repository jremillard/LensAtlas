# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4695134A/example-1
- source: US4695134A
- example: Example 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Compact photographic lens". It has 4
elements and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a focal length of 100.
- The patent adds a1 H² + a2 H⁴ + ... + b1 H³ + b2 H⁵ + ... to the sphere. H is the distance from
  the axis, which is never negative. The first term changes the focal length: the radius alone does
  not give the printed one.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.61 | 9.9 | 1.7725 / 49.6 | element 1 |
| 2 | 89.05 | 3.14 | air |  |
| 3 | -312.89 | 4.37 | 1.72825 / 28.5 | element 2, asphere |
| 4 | 28.09 | 5.45 | air |  |
| 5 | 70.58 | 6.83 | 1.8061 / 40.9 | element 3 |
| 6 | -59.52 | 0.56 | air |  |
| 7 | -123.1 | 2.18 | 1.58267 / 46.4 | element 4 |
| 8 | 180.43 | 3.61 | air |  |
| 9 | infinity | 69.61257 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.86071E-04 | -7.74502E-06 | -3.72917E-07 | -7.22408E-08 | 8.76563E-10 | 3.11453E-10 | -1.52559E-11 | 1.29812E-13 | 3.80984E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.

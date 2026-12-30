# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4695134A/example-2
- source: US4695134A
- example: Example 2 in text.md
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
| 1 | 30.58 | 9.22 | 1.7725 / 49.6 | element 1 |
| 2 | 109.33 | 2.92 | air |  |
| 3 | -231.13 | 5.71 | 1.72151 / 29.2 | element 2, asphere |
| 4 | 27.04 | 5.24 | air |  |
| 5 | 71.64 | 6.46 | 1.80619 / 40.9 | element 3 |
| 6 | -50.49 | 0.21 | air |  |
| 7 | -64.69 | 3.04 | 1.58267 / 46.4 | element 4 |
| 8 | 596.64 | 3.09 | air |  |
| 9 | infinity | 69.87917 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.81064E-04 | -1.23905E-07 | -3.28454E-07 | -6.46235E-08 | 6.40351E-10 | 2.43108E-10 | -1.43494E-12 | -1.6381E-13 | -6.52655E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table prints b3 = 2.43108D-13. Used here: 2.43108D-10, the size it has in examples 1 and 3.
  Then the light is sharp; with D-13 the edge of the beam misses by 18 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

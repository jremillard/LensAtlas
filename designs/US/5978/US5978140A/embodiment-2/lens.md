# Single lens with a diffractive surface, 10 mm F/2.8

- lens: US5978140A/embodiment-2
- source: US5978140A
- example: Second embodiment, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 2.8
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: AI

## Description

A single glass lens with two aspheric faces for a small light sensor, by Asahi Optical (Pentax).
About 70 fine rings on the front face, a diffractive surface, correct the color error of the very
dispersive glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A
  negative C2 focuses. The patent gives the terms P2, P4 and so on in wavelengths. Here they are
  multiplied by 0.58756 µm. The steps of the rings are made for 570 nm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.297 | 2 | 1.80518/25.4 | element 1, diffractive, asphere |
| 2 | 3.615 | 7.132978 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.35E-03 | 2.6E-04 | -3.05E-05 | 1.38E-05 |
| 2 | 0 | 8.9E-03 | 2.92E-03 | -1.03E-03 | 6.78E-04 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -7.31512E-03 | -1.7098E-04 | -5.36442E-06 | -1.03411E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 10 | mm | 0.04 | printed | Table 13, text.md |
| focal_length_diffractive | focal length of the rings alone | at 570 nm | 70.457 | mm | 2.3 | printed | text.md, below table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: P2 is printed as -1.2450E-1. The printed focal length of the rings (70.457 mm
  = -1/(2 P2 x 570 nm)) and that of the whole lens (10.00 mm) need -1.2450E+1, and so does the
  printed number of 70 rings.
- The two plates behind the lens (5.5 mm of 1.69680/55.5 and 3 mm of 1.51633/64.1) are left out
  because the air gaps around them are not in the table. They move the focus back by 3.3 mm.
- The place of the stop is not in the text; surface 1 is taken. The patent gives the front face an
  effective radius of 2.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

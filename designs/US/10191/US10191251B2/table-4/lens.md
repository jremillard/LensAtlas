# Wide-angle lens for visible and infrared light, 5 elements, 3.883 mm, f/2

- lens: US10191251B2/table-4
- source: US10191251B2
- example: Table 4, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.883
- f_number: 2
- half_field_deg: 52.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for visible and infrared light by Rays Optics from the patent "Optical lens". It
has 5 elements with 8 aspheric surfaces. The focal length is 3.883 mm at f/2, with a half field of
52.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A negative C2
  focuses. The patent calls the terms C1 and C2 and does not print the design wavelength. The
  numbers fit with the unit mm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.344 | 0.812 | 1.53 / 55.75 | asphere |
| 2 | 3.115 | 2.286 | air | asphere |
| 3 | -8.348 | 3.334 | 1.64 / 23.97 | asphere |
| 4 | -6.844 | 2.409 | air | asphere |
| 5 | infinity | 1.313 | air | stop |
| 6 | 5.359 | 1.913 | 1.44 / 94.95 |  |
| 7 | -9.623 | 2.47 | air |  |
| 8 | -12.556 | 0.3 | 1.64 / 23.97 | asphere |
| 9 | 8.089 | 0.377 | air | asphere |
| 10 | 6.837 | 1.635 | 1.53 / 55.75 | asphere |
| 11 | -5.959 | 5.992 | air | diffractive, asphere |
| 12 | infinity | 0.61 | 1.52 / 64.17 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.658E-03 | -7.884E-05 | 3.126E-06 | -5.407E-08 |
| 2 | 0 | -6.32E-04 | -8.546E-05 | -5.632E-06 | -1.236E-06 |
| 3 | 0 | -2.464E-03 | 4.376E-05 | -6.879E-06 | 1.078E-06 |
| 4 | 0 | -3.682E-04 | 1.835E-05 | 3.135E-06 | -1.587E-07 |
| 8 | 16.92 | -3.103E-03 | 0 | 0 | 0 |
| 9 | -7.793 | -3.109E-03 | 4.067E-04 | 0 | 0 |
| 10 | -4.575 | -4.439E-03 | 2.971E-04 | -1.504E-05 | 7.472E-07 |
| 11 | 2.006 | -3.899E-04 | -1.406E-05 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 11 | -1.048E-03 | 4.038E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.883 | mm | 0.03883 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the calculated focal length differs from
  the printed one by up to 1 percent.
- Without the diffractive terms the focal length is 2 percent too long and the image lies 0.2 mm
  behind the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.

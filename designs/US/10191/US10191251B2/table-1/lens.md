# Wide-angle lens for visible and infrared light, 5 elements, 3.984 mm, f/2

- lens: US10191251B2/table-1
- source: US10191251B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.984
- f_number: 2
- half_field_deg: 51.6
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for visible and infrared light by Rays Optics from the patent "Optical lens". It
has 5 elements with 8 aspheric surfaces. The focal length is 3.984 mm at f/2, with a half field of
51.6 degrees.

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
- Half field: 51.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.442 | 0.751 | 1.53 / 55.75 | asphere |
| 2 | 3.017 | 2.392 | air | asphere |
| 3 | -7.58 | 3.433 | 1.64 / 23.97 | asphere |
| 4 | -6.391 | 1.889 | air | asphere |
| 5 | infinity | 1.688 | air | stop |
| 6 | 6.64 | 1.763 | 1.44 / 94.95 |  |
| 7 | -7.81 | 2.462 | air |  |
| 8 | -9.774 | 0.3 | 1.64 / 23.97 | diffractive, asphere |
| 9 | 9.104 | 0.45 | air | asphere |
| 10 | 6.431 | 1.531 | 1.53 / 55.75 | asphere |
| 11 | -6.024 | 6.186 | air | asphere |
| 12 | infinity | 0.61 | 1.52 / 64.17 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.031E-03 | -8.09E-05 | 4.695E-06 | -9.313E-08 |
| 2 | 0 | -5.591E-04 | -1.908E-04 | -1.152E-05 | -1.412E-06 |
| 3 | 0 | -1.937E-03 | 9.177E-06 | -1.122E-05 | 1.83E-06 |
| 4 | 0 | -8.18E-05 | 3.206E-06 | 4.662E-06 | -2.115E-07 |
| 8 | 6.593 | -2.157E-03 | 0 | 0 | 0 |
| 9 | -6.251 | -4.432E-03 | 3.055E-04 | 0 | 0 |
| 10 | -3.68 | -4.799E-03 | 1.797E-04 | -1.512E-05 | 5.706E-07 |
| 11 | 2.024 | 4.021E-04 | -4.327E-05 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 8 | -9.58E-04 | -3.751E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.984 | mm | 0.03984 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the calculated focal length differs from
  the printed one by up to 1 percent.
- Without the diffractive terms the focal length is 2 percent too long and the image lies 0.2 mm
  behind the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.

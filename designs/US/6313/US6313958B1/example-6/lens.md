# Telephoto lens, 9 elements, 479.83 to 585 mm, f/4.12

- lens: US6313958B1/example-6
- source: US6313958B1
- example: Numerical example 6, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 479.83 to 585
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Diffractive-refractive photographic
optical system". It has 9 elements with spherical surfaces only. The focal length is 479.83 to 585
mm at f/4.12, with a half field of 2.12 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 in mm at the
  design wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A
  negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d10 | d13 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 585 | infinity | 4.12 | 2.12 | 34.91 | 31.99 | 112.9595 |
| 2 | 479.83 | 5530.041 | not given | not given | 61.3 | 5.6 | 112.9697 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.407 | 24 | 1.51633 / 64.2 | element 1 |
| 2 | -516.933 | 3.28 | air |  |
| 3 | 233.393 | 14 | 1.51633 / 64.2 | element 2 |
| 4 | 1871.499 | 9.17 | air |  |
| 5 | -556.137 | 7 | 1.8044 / 39.6 | element 3 |
| 6 | 268.75 | 139.04 | air |  |
| 7 | 92.373 | 11 | 1.51633 / 64.2 | element 4 |
| 8 | 272.36 | 0.74 | air |  |
| 9 | 69.257 | 5 | 1.63636 / 35.4 | element 5 |
| 10 | 56.305 | d10 | air |  |
| 11 | 210.582 | 7 | 1.84666 / 23.8 | element 6 |
| 12 | -190.113 | 2.8 | 1.85026 / 32.3 | element 7 |
| 13 | 101.491 | d13 | air |  |
| 14 | infinity | 2 | 1.45867 / 67.9 | element 8, diffractive |
| 15 | infinity | 17 | air |  |
| 16 | infinity | 36.07 | air | stop |
| 17 | infinity | 2 | 1.45867 / 67.9 | element 9, diffractive |
| 18 | infinity | 8 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 14 | -0.00031897 | -8.2315E-09 | -1.8189E-11 | 1.0168E-14 |
| 17 | 0.00040542 | 1.1251E-08 | 5.6484E-11 | -8.5385E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 585 | mm | 2.34 | printed | Numerical example 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The patent gives the object distance from the image plane. The table of positions gives it from
  surface 1.
- The term C2 of surface 17 is printed as "112510 x 10^-8". It is 1.12510 x 10^-8.
- Example 4 is left out: at least two of its numbers are misprinted.
- The table was read by an AI from the text of the patent and traced before it was taken.

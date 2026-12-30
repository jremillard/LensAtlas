# Telephoto lens, 9 elements, 476.93 to 585 mm, f/4.12

- lens: US6313958B1/example-7
- source: US6313958B1
- example: Numerical example 7, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 476.93 to 585
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Diffractive-refractive photographic
optical system". It has 9 elements with spherical surfaces only. The focal length is 476.93 to 585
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
| 1 | 585 | infinity | 4.12 | 2.12 | 40.34 | 33.04 | 123.0059 |
| 2 | 476.93 | 5529.964 | not given | not given | 67.3 | 6.08 | 123.0033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.658 | 24 | 1.50378 / 66.8 | element 1 |
| 2 | -464.463 | 1.82 | air |  |
| 3 | 237.912 | 14 | 1.49782 / 66.8 | element 2 |
| 4 | 3621.821 | 8.78 | air |  |
| 5 | -506.414 | 7 | 1.79952 / 42.2 | element 3 |
| 6 | 282.84 | 144.06 | air |  |
| 7 | 87.192 | 11 | 1.50378 / 66.8 | element 4 |
| 8 | 266.479 | 0.15 | air |  |
| 9 | 70.645 | 5 | 1.61293 / 37 | element 5 |
| 10 | 55.675 | d10 | air |  |
| 11 | 214.492 | 7 | 1.84666 / 23.8 | element 6 |
| 12 | -182.787 | 2.8 | 1.85026 / 32.3 | element 7 |
| 13 | 101.326 | d13 | air |  |
| 14 | infinity | 2 | 1.51633 / 64.2 | element 8, diffractive |
| 15 | infinity | 8.32 | air |  |
| 16 | infinity | 25.72 | air | stop |
| 17 | infinity | 2 | 1.51633 / 64.2 | element 9, diffractive |
| 18 | infinity | 8 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 14 | -0.00048371 | -1.828E-08 | -3.1559E-11 | 2.3243E-14 |
| 17 | 0.00058064 | 2.5296E-08 | 8.6188E-11 | -1.2848E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 585 | mm | 2.34 | printed | Numerical example 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The patent gives the object distance from the image plane. The table of positions gives it from
  surface 1.
- The powers of ten of the phase terms are printed without the 10. The index of the glass with the
  Abbe number 64.2 is once printed as 1.51533, else as 1.51633. The file has 1.51633.
- The table was read by an AI from the text of the patent and traced before it was taken.

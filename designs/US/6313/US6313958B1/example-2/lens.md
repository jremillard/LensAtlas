# Telephoto lens, 11 elements, 260.44 to 292.5 mm, f/2.91

- lens: US6313958B1/example-2
- source: US6313958B1
- example: Numerical example 2, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 260.44 to 292.5
- f_number: 2.91
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Diffractive-refractive photographic
optical system". It has 11 elements with spherical surfaces only. The focal length is 260.44 to
292.5 mm at f/2.91, with a half field of 4.23 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 in mm at the
  design wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A
  negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 292.5 | infinity | 2.91 | 4.23 | 14.52 | 30.06 | 71.68517 |
| 2 | 260.44 | 2734.125 | not given | not given | 37.23 | 7.35 | 71.68973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.178 | 13.5 | 1.50378 / 66.8 | element 1 |
| 2 | -605.902 | 0.15 | air |  |
| 3 | 124.253 | 11 | 1.48749 / 70.2 | element 2 |
| 4 | 626.963 | 7.78 | air |  |
| 5 | -1452.331 | 5 | 1.64831 / 33.8 | element 3 |
| 6 | 182.85 | 22.29 | air |  |
| 7 | 65.858 | 11 | 1.48749 / 70.2 | element 4 |
| 8 | 124.251 | 9.43 | air |  |
| 9 | 58.061 | 5.7 | 1.6398 / 34.5 | element 5 |
| 10 | 42.33 | d10 | air |  |
| 11 | 219.103 | 7 | 1.84666 / 23.8 | element 6 |
| 12 | -122.454 | 3 | 1.85026 / 32.3 | element 7 |
| 13 | 87.573 | d13 | air |  |
| 14 | -608.393 | 2.5 | 1.61293 / 37 | element 8 |
| 15 | 123.345 | 5.5 | 1.883 / 40.8 | element 9 |
| 16 | -434.291 | 4 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.2 | element 10, diffractive |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 26.76 | air | stop |
| 20 | infinity | 2 | 1.51633 / 64.2 | element 11, diffractive |
| 21 | infinity | 8 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 17 | -0.00042874 | -1.7437E-08 | -5.2578E-11 | 2.4977E-14 |
| 20 | 0.00050807 | 4.774E-08 | 4.9894E-11 | -5.0793E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.5 | mm | 1.17 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The patent gives the object distance from the image plane. The table of positions gives it from
  surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Telephoto lens, 10 elements, 268.83 to 292.5 mm, f/2.91

- lens: US6313958B1/example-3
- source: US6313958B1
- example: Numerical example 3, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 268.83 to 292.5
- f_number: 2.91
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Diffractive-refractive photographic
optical system". It has 10 elements with spherical surfaces only. The focal length is 268.83 to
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 292.5 | infinity | 2.91 | 4.23 | 23.76 | 39.31 | 73.32474 |
| 2 | 268.83 | 2729.955 | not given | not given | 39.95 | 23.12 | 73.31754 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.301 | 17.5 | 1.51633 / 64.2 | element 1 |
| 2 | -749.188 | 6.5 | air |  |
| 3 | 100.105 | 17.5 | 1.51633 / 64.2 | element 2 |
| 4 | -800.725 | 1.83 | air |  |
| 5 | -511.463 | 5 | 1.85026 / 32.3 | element 3 |
| 6 | 223.093 | 19.32 | air |  |
| 7 | 53.139 | 5 | 1.7555 / 25.1 | element 4 |
| 8 | 45.149 | d8 | air |  |
| 9 | -250.152 | 6.2 | 1.84666 / 23.8 | element 5 |
| 10 | -81.048 | 3.2 | 1.6445 / 40.8 | element 6 |
| 11 | 85.355 | d11 | air |  |
| 12 | 253.089 | 2.5 | 1.7495 / 35.3 | element 7 |
| 13 | 95.351 | 6 | 1.803 / 46.7 | element 8 |
| 14 | -441.117 | 3 | air |  |
| 15 | infinity | 5 | air | stop |
| 16 | infinity | 2 | 1.45867 / 67.9 | element 9, diffractive |
| 17 | infinity | 14.55 | air |  |
| 18 | infinity | 2 | 1.51633 / 64.2 | element 10 |
| 19 | infinity | 14.55 | air |  |
| 20 | infinity | 2 | 1.45867 / 67.9 | glass block, diffractive |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 16 | -0.0005182 | -1.7831E-08 | -3.4457E-11 | 3.1269E-14 |
| 20 | 0.00066911 | 4.0904E-08 | 7.4202E-11 | -7.6031E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.5 | mm | 1.17 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The patent gives the object distance from the image plane. The table of positions gives it from
  surface 1.
- **Misprint corrected:** radius of surface 6 from 233.093 to 223.093. As printed, the focal length
  is 3.4 % too short, the image is not sharp and the image moves by 1.3 mm when the lens is focused
  at 3 m.
- The table was read by an AI from the text of the patent and traced before it was taken.

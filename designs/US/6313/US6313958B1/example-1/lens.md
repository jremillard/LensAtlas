# Telephoto lens, 11 elements, 260.84 to 292.5 mm, f/2.91

- lens: US6313958B1/example-1
- source: US6313958B1
- example: Numerical example 1, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 260.84 to 292.5
- f_number: 2.91
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Diffractive-refractive photographic
optical system". It has 11 elements with spherical surfaces only. The focal length is 260.84 to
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
| 1 | 292.5 | infinity | 2.91 | 4.23 | 14.47 | 31 | 69.295 |
| 2 | 260.84 | 2734.115 | not given | not given | 36.82 | 8.65 | 69.29785 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.121 | 13.5 | 1.51633 / 64.2 | element 1 |
| 2 | -705.064 | 0.15 | air |  |
| 3 | 123.991 | 11 | 1.51633 / 64.2 | element 2 |
| 4 | 554.293 | 8.2 | air |  |
| 5 | -2342.29 | 5 | 1.6727 / 32.1 | element 3 |
| 6 | 176.196 | 22.09 | air |  |
| 7 | 66.589 | 11 | 1.48749 / 70.2 | element 4 |
| 8 | 127.559 | 8.32 | air |  |
| 9 | 58.679 | 5.7 | 1.65446 / 33.6 | element 5 |
| 10 | 42.847 | d10 | air |  |
| 11 | 226.342 | 7 | 1.84666 / 23.8 | element 6 |
| 12 | -121.673 | 3 | 1.85026 / 32.3 | element 7 |
| 13 | 88.134 | d13 | air |  |
| 14 | -523.886 | 2.5 | 1.60342 / 38 | element 8 |
| 15 | 128.755 | 5.5 | 1.883 / 40.8 | element 9 |
| 16 | -392.575 | 4 | air |  |
| 17 | infinity | 2 | 1.45867 / 67.9 | element 10, diffractive |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 29.16 | air | stop |
| 20 | infinity | 2 | 1.45867 / 67.9 | element 11, diffractive |
| 21 | infinity | 8 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 17 | -0.00041937 | -1.3254E-08 | -4.8155E-11 | 2.1106E-14 |
| 20 | 0.00050455 | 4.3473E-08 | 4.4155E-11 | -3.8314E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.5 | mm | 1.17 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The patent gives the object distance from the image plane. The table of positions gives it from
  surface 1.
- The index of the glass with the Abbe number 64.2 is once printed as 1.51533, else as 1.51633. The
  file has 1.51633.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Telephoto lens, 11 elements, 333.57 to 390 mm, f/2.91

- lens: US6313958B1/example-5
- source: US6313958B1
- example: Numerical example 5, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 333.57 to 390
- f_number: 2.91
- half_field_deg: 3.175
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Diffractive-refractive photographic
optical system". It has 11 elements with spherical surfaces only. The focal length is 333.57 to 390
mm at f/2.91, with a half field of 3.175 degrees. The table gives 2 positions.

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
| 1 | 390 | infinity | 2.91 | 3.175 | 18.42 | 37.15 | 67.8247 |
| 2 | 333.57 | 3666.505 | not given | not given | 45.34 | 10.23 | 67.83389 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.714 | 24.11 | 1.50378 / 66.8 | element 1 |
| 2 | -550.049 | 6.33 | air |  |
| 3 | 144.933 | 18.19 | 1.50378 / 66.8 | element 2 |
| 4 | 986.476 | 5.33 | air |  |
| 5 | -735.669 | 7 | 1.8044 / 39.6 | element 3 |
| 6 | 204.691 | 44.02 | air |  |
| 7 | 72.198 | 16 | 1.50373 / 66.8 | element 4 |
| 8 | 167.885 | 0.23 | air |  |
| 9 | 67.571 | 6.5 | 1.6727 / 32.1 | element 5 |
| 10 | 47.593 | d10 | air |  |
| 11 | 210.803 | 7.5 | 1.84666 / 23.8 | element 6 |
| 12 | -233.908 | 3.5 | 1.85026 / 32.3 | element 7 |
| 13 | 96.102 | d13 | air |  |
| 14 | -891.803 | 3 | 1.7555 / 25.1 | element 8 |
| 15 | 546.978 | 6 | 1.84666 / 23.9 | element 9 |
| 16 | -387.306 | 5 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.2 | element 10, diffractive |
| 18 | infinity | 9.92 | air |  |
| 19 | infinity | 33.47 | air | stop |
| 20 | infinity | 2 | 1.51633 / 64.2 | element 11, diffractive |
| 21 | infinity | 8 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 17 | -0.00038943 | -6.7009E-10 | -2.292E-11 | 1.4908E-14 |
| 20 | 0.00051767 | 1.1872E-08 | 3.557E-11 | -6.6293E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Numerical example 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The patent gives the object distance from the image plane. The table of positions gives it from
  surface 1.
- **Misprint corrected:** space 3 from 13.19 to 18.19. As printed, the focal length is 9 % too long,
  the axis rays miss each other by 7 mm and the image moves when the lens is focused at 4 m.
- The table was read by an AI from the text of the patent and traced before it was taken.

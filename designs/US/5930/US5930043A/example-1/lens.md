# Camera lens with a diffractive plane, 6 elements, 51.75 mm, f/1.46

- lens: US5930043A/example-1
- source: US5930043A
- example: Numerical Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.75
- f_number: 1.46
- half_field_deg: 22.66
- wavelength_um: 0.5876
- reading: AI

## Description

A fast standard lens for a 35 mm reflex camera by Canon. Next to the stop it has a thin plate with
diffractive grooves, which correct color and spherical aberration. It has 6 glass elements with the
plate. This is numerical example 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.883 | 4.18 | 1.83481 / 42.7 | element 1 |
| 2 | 307.761 | 0.15 | air |  |
| 3 | 26.369 | 3.99 | 1.88300 / 40.8 | element 2 |
| 4 | 38.94 | 1.06 | air |  |
| 5 | 53.377 | 1.93 | 1.67270 / 32.1 | element 3 |
| 6 | 19.976 | 11.06 | air |  |
| 7 | infinity | 2.56 | air | stop |
| 8 | infinity | 1.8 | 1.51633 / 64.2 | filter or cover plate |
| 9 | infinity | 4.27 | air | flat face, diffractive |
| 10 | -21.747 | 3.87 | 1.80518 / 25.4 | element 4 |
| 11 | 1357.873 | 0.97 | air |  |
| 12 | -119.266 | 4.93 | 1.88300 / 40.8 | element 5 |
| 13 | -30.487 | 0.15 | air |  |
| 14 | 138.664 | 5.75 | 1.88300 / 40.8 | element 6 |
| 15 | -47.991 | 37.519 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 9 | -6.504E-04 | 1.3974E-06 | -3.6305E-09 | -9.2017E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.75 | mm | 0.207 | printed | lens table of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

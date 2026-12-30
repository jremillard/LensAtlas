# Telephoto lens, 15 elements, 391.92 mm, f/4.12

- lens: US6381079B1/example-2
- source: US6381079B1
- example: Numerical example 2, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.92
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 391.92 mm at
f/4.12, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 in mm at the
  design wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.355 | 10.8 | 1.68644 / 55 | element 1 |
| 2 | infinity | 5.34 | 1.487 / 70.4 | element 2, diffractive |
| 3 | -386.973 | 0.35 | air |  |
| 4 | 88.208 | 10.63 | 1.487 / 70.4 | element 3 |
| 5 | 345.383 | 6.1 | air |  |
| 6 | -715.148 | 3.8 | 1.72401 / 33.1 | element 4 |
| 7 | 129.822 | 0.3 | air |  |
| 8 | 66.014 | 10.65 | 1.487 / 70.4 | element 5 |
| 9 | 254.744 | 14.96 | air |  |
| 10 | 43.284 | 5.5 | 1.7713 / 27.3 | element 6 |
| 11 | 32.352 | 14.38 | air |  |
| 12 | 215.154 | 1.8 | 1.43387 / 95.1 | element 7 |
| 13 | 59.304 | 13.31 | air |  |
| 14 | infinity | 8.71 | air | stop |
| 15 | 225.007 | 1.3 | 1.885 / 41 | element 8 |
| 16 | 37.005 | 5.15 | 1.487 / 70.4 | element 9 |
| 17 | -77.098 | 0.15 | air |  |
| 18 | 73.675 | 4.44 | 1.79788 / 24.4 | element 10 |
| 19 | -53.89 | 1.3 | 1.885 / 41 | element 11 |
| 20 | 41.585 | 2.75 | air |  |
| 21 | -132.852 | 1.3 | 1.885 / 41 | element 12 |
| 22 | 90.209 | 1.09 | air |  |
| 23 | 67.44 | 5.73 | 1.61282 / 35.4 | element 13 |
| 24 | -33.05 | 1.4 | 1.885 / 41 | element 14 |
| 25 | -136.308 | 29.64 | air |  |
| 26 | 99.208 | 5.62 | 1.51857 / 54.4 | element 15 |
| 27 | -147.386 | 2.5 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 29 | infinity | 60.72971 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -5.4108E-05 | 2.0335E-09 | -2.9056E-13 | 3.7718E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.92001 | mm | 1.57 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

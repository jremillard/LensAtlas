# Telephoto lens, 15 elements, 392.0167 mm, f/4.12

- lens: US6381079B1/example-3
- source: US6381079B1
- example: Numerical example 3, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.0167
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 392.0167 mm
at f/4.12, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.863 | 14.46 | 1.51812 / 67.2 | element 1 |
| 2 | -457.003 | 10 | air |  |
| 3 | 91.306 | 9.96 | 1.487 / 70.4 | element 2 |
| 4 | 353.968 | 3.57 | air |  |
| 5 | -840.001 | 3.3 | 1.62097 / 43 | element 3 |
| 6 | infinity | 3 | 1.77096 / 39.9 | element 4, diffractive |
| 7 | 168.456 | 0.3 | air |  |
| 8 | 82.324 | 9.23 | 1.487 / 70.4 | element 5 |
| 9 | 345.491 | 0.15 | air |  |
| 10 | 55.755 | 5.5 | 1.64913 / 32.1 | element 6 |
| 11 | 43.097 | 41.08 | air |  |
| 12 | 884.107 | 2 | 1.43387 / 95.1 | element 7 |
| 13 | 62.2 | 28 | air |  |
| 14 | infinity | 8.5 | air | stop |
| 15 | 92.177 | 1.3 | 1.85083 / 23.3 | element 8 |
| 16 | 31.966 | 4.76 | 1.487 / 70.4 | element 9 |
| 17 | -88.597 | 0.15 | air |  |
| 18 | 63.347 | 4.02 | 1.73942 / 26.6 | element 10 |
| 19 | -64.149 | 1.3 | 1.78 / 50 | element 11 |
| 20 | 31.245 | 3.43 | air |  |
| 21 | -65.691 | 1.3 | 1.885 / 41 | element 12 |
| 22 | 151.587 | 0.68 | air |  |
| 23 | 100.98 | 5.56 | 1.65883 / 31.2 | element 13 |
| 24 | -27.118 | 1.4 | 1.78 / 50 | element 14 |
| 25 | -139.425 | 20.73 | air |  |
| 26 | 92.274 | 6.82 | 1.56113 / 63.1 | element 15 |
| 27 | -87.299 | 4 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 29 | infinity | 59.57357 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -6.7463E-05 | 3.0549E-09 | -4.3602E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.01666 | mm | 1.57 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

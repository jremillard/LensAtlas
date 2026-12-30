# Telephoto lens, 15 elements, 392.0161 mm, f/4.12

- lens: US6381079B1/example-4
- source: US6381079B1
- example: Numerical example 4, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.0161
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 392.0161 mm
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
| 1 | 127.789 | 14.09 | 1.51584 / 67.5 | element 1 |
| 2 | -464.452 | 10 | air |  |
| 3 | 91.726 | 9.7 | 1.487 / 70.4 | element 2 |
| 4 | 333.812 | 3.67 | air |  |
| 5 | -852.657 | 3.8 | 1.63471 / 45.5 | element 3 |
| 6 | 134.138 | 0.3 | air |  |
| 7 | 76.696 | 11.95 | 1.487 / 70.4 | element 4 |
| 8 | infinity | 3 | 1.52807 / 51.2 | element 5, diffractive |
| 9 | 283.429 | 0.15 | air |  |
| 10 | 53.244 | 5.5 | 1.76765 / 28.4 | element 6 |
| 11 | 41.723 | 38.7 | air |  |
| 12 | 396.112 | 2 | 1.43387 / 95.1 | element 7 |
| 13 | 62.569 | 30.04 | air |  |
| 14 | infinity | 8.5 | air | stop |
| 15 | 81.333 | 1.3 | 1.85402 / 24.3 | element 8 |
| 16 | 26.492 | 4.71 | 1.55767 / 43.7 | element 9 |
| 17 | -152.9 | 0.5 | air |  |
| 18 | 81.168 | 3.86 | 1.76265 / 25.7 | element 10 |
| 19 | -55.013 | 1.3 | 1.83442 / 44.6 | element 11 |
| 20 | 34.22 | 3.18 | air |  |
| 21 | -64.089 | 1.3 | 1.78 / 50 | element 12 |
| 22 | 144.632 | 0.5 | air |  |
| 23 | 102.072 | 5.01 | 1.65902 / 31.2 | element 13 |
| 24 | -31.42 | 1.4 | 1.885 / 41 | element 14 |
| 25 | -121.572 | 18.85 | air |  |
| 26 | 108.422 | 7.17 | 1.58469 / 62.3 | element 15 |
| 27 | -67.849 | 3 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 29 | infinity | 60.63123 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -8.2834E-05 | 6.8948E-09 | -9.195E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.01611 | mm | 1.57 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

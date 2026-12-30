# Telephoto lens, 15 elements, 392.0185 mm, f/4.12

- lens: US6381079B1/example-1
- source: US6381079B1
- example: Numerical example 1, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.0185
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 392.0185 mm
at f/4.12, with a half field of 3.16 degrees.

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
| 1 | 143.061 | 10.66 | 1.57405 / 62.9 | element 1 |
| 2 | infinity | 5.59 | 1.487 / 70.4 | element 2, diffractive |
| 3 | -357.061 | 0.35 | air |  |
| 4 | 88.695 | 10.81 | 1.487 / 70.4 | element 3 |
| 5 | 342.682 | 5.92 | air |  |
| 6 | -757.906 | 4 | 1.71444 / 44.3 | element 4 |
| 7 | 128.882 | 0.3 | air |  |
| 8 | 69.902 | 11.14 | 1.487 / 70.4 | element 5 |
| 9 | 324.721 | 2.52 | air |  |
| 10 | 58.862 | 5.9 | 1.65269 / 31.6 | element 6 |
| 11 | 41.561 | 40.08 | air |  |
| 12 | 765.494 | 1.8 | 1.43387 / 95.1 | element 7 |
| 13 | 62.713 | 29.06 | air |  |
| 14 | infinity | 8.5 | air | stop |
| 15 | 73.825 | 1.3 | 1.86066 / 26.7 | element 8 |
| 16 | 32.351 | 4.72 | 1.487 / 70.4 | element 9 |
| 17 | -116.905 | 0.15 | air |  |
| 18 | 74.013 | 3.85 | 1.76616 / 27.2 | element 10 |
| 19 | -70.625 | 1.3 | 1.78 / 50 | element 11 |
| 20 | 36.072 | 3.27 | air |  |
| 21 | -69.404 | 1.3 | 1.78 / 50 | element 12 |
| 22 | 92.9 | 1.03 | air |  |
| 23 | 84.383 | 4.98 | 1.6219 / 34.4 | element 13 |
| 24 | -37.725 | 1.4 | 1.80048 / 47.7 | element 14 |
| 25 | -135.682 | 23.9 | air |  |
| 26 | 92.168 | 6.68 | 1.50067 / 67.3 | element 15 |
| 27 | -92.185 | 1 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.2 | glass block |
| 29 | infinity | 62.5353 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -4.4387E-05 | 5.8991E-10 | -1.8813E-13 | 3.4991E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.01852 | mm | 1.57 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

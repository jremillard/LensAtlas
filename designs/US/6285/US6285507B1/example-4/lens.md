# Scanner lens, 6 elements, 65.4 mm, f/5.4

- lens: US6285507B1/example-4
- source: US6285507B1
- example: Example 4, table 4, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65.4
- f_number: 5.4
- magnification: -0.158
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 6
elements with spherical surfaces only. The focal length is 65.4 mm at f/5.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 431.56 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.358 | 2.764 | 1.7883 / 47.3 | element 1 |
| 2 | 47.026 | 1.059 | air |  |
| 3 | 16.596 | 2.61 | 1.8098 / 24.3 | element 2 |
| 4 | 11.097 | 1.16 | air |  |
| 5 | infinity | 6.414 | air | stop |
| 6 | 58.025 | 1.5 | 1.8052 / 25.4 | element 3 |
| 7 | 31.15 | 5.318 | air |  |
| 8 | -8.302 | 1.5 | 1.8467 / 23.8 | element 4 |
| 9 | -10.745 | 0.5 | air |  |
| 10 | -22.676 | 4.674 | 1.5654 / 62.2 | element 5 |
| 11 | -14.228 | 21.061 | air |  |
| 12 | infinity | 7.839 | 1.493 / 58 | element 6, diffractive |
| 13 | -39.851 | 40.04067 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 12 | -0.00011679999999999999 | 1.6907E-07 | -3.0881E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.4 | mm | 0.262 | printed | Example 4, table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

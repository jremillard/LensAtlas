# Scanner lens, 6 elements, 78.3 mm, f/5.2

- lens: US6285507B1/example-6
- source: US6285507B1
- example: Example 6, table 6, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.3
- f_number: 5.2
- magnification: -0.2
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 6
elements with spherical surfaces only. The focal length is 78.3 mm at f/5.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 420.27 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.645 | 3.966 | 1.7924 / 46.9 | element 1 |
| 2 | 40.043 | 0.5 | air |  |
| 3 | 18 | 1.5 | 1.7436 / 26.4 | element 2 |
| 4 | 11.651 | 4.89 | air |  |
| 5 | infinity | 4.572 | air | stop |
| 6 | -82.085 | 1.5 | 1.5161 / 53.1 | element 3 |
| 7 | 4605.435 | 3.819 | air |  |
| 8 | -10.45 | 1.5 | 1.8069 / 24.4 | element 4 |
| 9 | -15.522 | 0.716 | air |  |
| 10 | -30.622 | 4.038 | 1.805 / 46.5 | element 5 |
| 11 | -17.265 | 44.6 | air |  |
| 12 | 108.283 | 7.382 | 1.493 / 58 | element 6 |
| 13 | -170.618 | 29.98409 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 13 | -0.00013854 | 1.5108999999999999E-07 | -8.644899999999999E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.3 | mm | 0.313 | printed | Example 6, table 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

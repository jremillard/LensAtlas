# Scanner lens, 4 elements, 65.1 mm, f/5.3

- lens: US6285507B1/example-1
- source: US6285507B1
- example: Example 1, table 1, in text.md
- type: scanner lens
- elements: 4
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65.1
- f_number: 5.3
- magnification: -0.158
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 4
elements with spherical surfaces only. The focal length is 65.1 mm at f/5.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 425.05 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.676 | 3.423 | 1.805 / 46.5 | element 1 |
| 2 | 42.655 | 0.5 | air |  |
| 3 | 16.982 | 5.175 | 1.845 / 23.5 | element 2 |
| 4 | 8.668 | 7.411 | air |  |
| 5 | infinity | 7.302 | air | stop |
| 6 | -16.934 | 4.225 | 1.518 / 69.4 | element 3 |
| 7 | -12.3 | 29.726 | air |  |
| 8 | 171.309 | 5.417 | 1.493 / 58 | element 4, diffractive |
| 9 | -66.087 | 40.04606 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -0.00041583 | 3.6495999999999995E-07 | -5.6957E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.1 | mm | 0.26 | printed | Example 1, table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The table prints the magnification without the minus sign; in the other examples it has one.
- The table was read by an AI from the text of the patent and traced before it was taken.

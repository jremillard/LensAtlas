# Scanner lens, 5 elements, 64.7 mm, f/5.3

- lens: US6285507B1/example-2
- source: US6285507B1
- example: Example 2, table 2, in text.md
- type: scanner lens
- elements: 5
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 64.7
- f_number: 5.3
- magnification: -0.158
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 5
elements with spherical surfaces only. The focal length is 64.7 mm at f/5.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 437.39 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.698 | 2.894 | 1.805 / 46.5 | element 1 |
| 2 | 39.751 | 0.5 | air |  |
| 3 | 20.138 | 3.395 | 1.845 / 23.5 | element 2 |
| 4 | 11.765 | 1.937 | air |  |
| 5 | infinity | 10.911 | air | stop |
| 6 | -9.207 | 2.257 | 1.845 / 23.5 | element 3 |
| 7 | -12.712 | 0.5 | air |  |
| 8 | -27.682 | 4.21 | 1.6258 / 56.1 | element 4 |
| 9 | -15.518 | 29.796 | air |  |
| 10 | 205.69 | 4.45 | 1.493 / 58 | element 5, diffractive |
| 11 | -108.273 | 30.02981 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | -0.00015898000000000003 | 1.0965999999999999E-07 | -1.0905E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 64.7 | mm | 0.259 | printed | Example 2, table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

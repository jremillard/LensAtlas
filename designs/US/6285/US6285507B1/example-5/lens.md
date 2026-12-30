# Scanner lens, 6 elements, 45.2 mm, f/4.4

- lens: US6285507B1/example-5
- source: US6285507B1
- example: Example 5, table 5, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.2
- f_number: 4.4
- magnification: -0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 6
elements with spherical surfaces only. The focal length is 45.2 mm at f/4.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 453.39 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.639 | 3.192 | 1.8223 / 32.4 | element 1 |
| 2 | 72.466 | 4.023 | air |  |
| 3 | 42.943 | 1.5 | 1.845 / 23.5 | element 2 |
| 4 | 9.467 | 0.829 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 12.535 | 6.265 | 1.5806 / 60.4 | element 3 |
| 7 | 18.249 | 4.516 | air |  |
| 8 | -8.161 | 1.764 | 1.845 / 23.5 | element 4 |
| 9 | -11.445 | 0.5 | air |  |
| 10 | -21.586 | 3.912 | 1.805 / 46.5 | element 5 |
| 11 | -13.188 | 12.219 | air |  |
| 12 | 122.174 | 6.677 | 1.493 / 58 | element 6 |
| 13 | -32.227 | 29.99552 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 13 | -0.00036975 | 5.1018E-07 | -1.1874E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.2 | mm | 0.181 | printed | Example 5, table 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

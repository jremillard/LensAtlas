# Wide-angle zoom lens, 12 elements, 20.6 to 34.08 mm, f/3.6 to 4.6

- lens: US6671104B2/example-1
- source: US6671104B2
- example: Numerical example 1, in text.md
- type: wide-angle zoom lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34.08
- f_number: 3.6 to 4.6
- half_field_deg: 46.4 to 32.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical instrument
using the same". It has 12 elements with spherical surfaces only. The focal length is 20.6 to 34.08
mm at f/3.6 to 4.6, with a half field of 46.4 to 32.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d24 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 3.6 | 46.4 | 8.13 | 16.79 | 38.30327 |
| 2 | 23.99 | not given | not given | 10.15 | 10.45 | 42.6212 |
| 3 | 34.08 | 4.6 | 32.4 | 8.14 | 1.47 | 53.60851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.714 | 4.1 | 1.62299 / 58.1 | element 1 |
| 2 | 259.03 | 0.1 | air |  |
| 3 | 58.293 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 22.586 | d4 | air |  |
| 5 | 41.901 | 1.4 | 1.8061 / 41 | element 3 |
| 6 | 16.81 | 4.69 | air |  |
| 7 | 124.961 | 1.3 | 1.7725 / 49.6 | element 4 |
| 8 | 36.441 | 2.8 | air |  |
| 9 | 26.03 | 3 | 1.84666 / 23.8 | element 5 |
| 10 | 61.76 | d10 | air |  |
| 11 | 63.155 | 2.2 | 1.58313 / 59.4 | element 6 |
| 12 | -67.564 | 1.78 | air |  |
| 13 | infinity | 0.92 | air | stop |
| 14 | 40.454 | 6.9 | 1.62606 / 39.2 | element 7 |
| 15 | -65.076 | 3.5 | air |  |
| 16 | -16.751 | 2.5 | 1.84666 / 23.8 | element 8 |
| 17 | -64.033 | 3.8 | 1.7859 / 44.2 | element 9 |
| 18 | -20.983 | 0.2 | air |  |
| 19 | 54.385 | 1.2 | 1.83481 / 42.7 | element 10 |
| 20 | 24.012 | 1.37 | air |  |
| 21 | 272.074 | 2.5 | 1.497 / 81.5 | element 11 |
| 22 | -26.692 | 0.2 | air |  |
| 23 | -251.396 | 2.15 | 1.497 / 81.5 | element 12 |
| 24 | -81.678 | d24 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 24 | -0.000369445 | -8.31813E-08 | -6.71669E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0927 | printed | Numerical example 1, in text.md |
| f_2 | focal length | position 2 | 23.99 | mm | 0.0927 | printed | Numerical example 1, in text.md |
| f_3 | focal length | position 3 | 34.08 | mm | 0.0927 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm. The table calls the terms C1,
  C2 and C3.
- The table was read by an AI from the text of the patent and traced before it was taken.

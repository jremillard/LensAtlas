# Wide-angle zoom lens, 11 elements, 20.61 to 34.07 mm, f/3.6 to 4.6

- lens: US6671104B2/example-2
- source: US6671104B2
- example: Numerical example 2, in text.md
- type: wide-angle zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 34.07
- f_number: 3.6 to 4.6
- half_field_deg: 46.4 to 32.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical instrument
using the same". It has 11 elements and 1 aspheric surface. The focal length is 20.61 to 34.07 mm at
f/3.6 to 4.6, with a half field of 46.4 to 32.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d22 |
|---|---|---|---|---|---|---|
| 1 | 20.61 | 3.6 | 46.4 | 9.94 | 17.89 | 37.72852 |
| 2 | 24.41 | not given | not given | 9.94 | 11.43 | 42.04079 |
| 3 | 34.07 | 4.6 | 32.4 | 9.94 | 1.46 | 53.04042 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.88 | 1.7 | 1.7859 / 44.2 | element 1 |
| 2 | 22.221 | d2 | air | asphere |
| 3 | 36.075 | 1.4 | 1.8061 / 41 | element 2 |
| 4 | 17.44 | 6.48 | air |  |
| 5 | 79.478 | 1.3 | 1.7725 / 49.6 | element 3 |
| 6 | 34.019 | 2.8 | air |  |
| 7 | 26.36 | 3 | 1.84666 / 23.8 | element 4 |
| 8 | 53.27 | d8 | air |  |
| 9 | 42.656 | 2.2 | 1.58313 / 59.4 | element 5 |
| 10 | -85.603 | 1.78 | air |  |
| 11 | infinity | 0.92 | air | stop |
| 12 | 38.643 | 6.9 | 1.62606 / 39.2 | element 6 |
| 13 | -92.606 | 3.5 | air |  |
| 14 | -19.092 | 2.5 | 1.84666 / 23.8 | element 7 |
| 15 | -88.57 | 3.8 | 1.7859 / 44.2 | element 8 |
| 16 | -25.376 | 0.2 | air |  |
| 17 | 85.666 | 1.2 | 1.83481 / 42.7 | element 9 |
| 18 | 24.569 | 1.4 | air |  |
| 19 | 1843.68 | 3 | 1.497 / 81.5 | element 10 |
| 20 | -22.248 | 0.2 | air |  |
| 21 | 81.162 | 1.65 | 1.497 / 81.5 | element 11 |
| 22 | 500 | d22 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.994999E-06 | -2.145976E-08 | 5.675864E-11 | -1.592959E-13 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 22 | -0.000355308 | 2.3382E-07 | -1.06132E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0927 | printed | Numerical example 2, in text.md |
| f_2 | focal length | position 2 | 24.41 | mm | 0.0927 | printed | Numerical example 2, in text.md |
| f_3 | focal length | position 3 | 34.07 | mm | 0.0927 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm. The table calls the terms C1,
  C2 and C3.
- The table was read by an AI from the text of the patent and traced before it was taken.

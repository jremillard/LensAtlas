# Wide-angle zoom lens, 10 elements, 22.89 to 52.88 mm, f/3.9 to 5.9

- lens: US6671104B2/example-3
- source: US6671104B2
- example: Numerical example 3, in text.md
- type: wide-angle zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.89 to 52.88
- f_number: 3.9 to 5.9
- half_field_deg: 43.4 to 22.25
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical instrument
using the same". It has 10 elements and 1 aspheric surface. The focal length is 22.89 to 52.88 mm at
f/3.9 to 5.9, with a half field of 43.4 to 22.25 degrees. The table gives 3 positions.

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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 22.89 | 3.9 | 43.4 | 26.64 | 0 | 1.8 | 37.75409 |
| 2 | 35.04 | not given | not given | 11.01 | 4.13 | 7.88 | 37.73659 |
| 3 | 52.88 | 5.9 | 22.25 | 1.07 | 10.2 | 16.8 | 37.71569 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.638 | 1.44 | 1.8061 / 40.9 | element 1 |
| 2 | 15.779 | 7.64 | air | diffractive |
| 3 | 148.249 | 1.2 | 1.71999 / 50.2 | element 2 |
| 4 | 23.5 | 0.09 | 1.51282 / 50.9 | element 3 |
| 5 | 18.862 | 2.62 | air | asphere |
| 6 | 24.935 | 4.3 | 1.74 / 28.3 | element 4 |
| 7 | 143.967 | d7 | air |  |
| 8 | 26.538 | 2.6 | 1.51742 / 52.4 | element 5 |
| 9 | -63.216 | 0.6 | air |  |
| 10 | infinity | 0.6 | air | stop |
| 11 | 19.645 | 3.5 | 1.51742 / 52.4 | element 6 |
| 12 | -322.19 | 0.43 | air |  |
| 13 | -41.353 | 7.5 | 1.72825 / 28.5 | element 7 |
| 14 | 17.293 | 1.85 | air |  |
| 15 | 54.438 | 2.5 | 1.57099 / 50.8 | element 8 |
| 16 | -22.312 | d16 | air |  |
| 17 | infinity | d17 | air | fixed stop |
| 18 | -35.503 | 1 | 1.71999 / 50.2 | element 9 |
| 19 | 68.537 | 0.63 | air |  |
| 20 | 211.562 | 3.4 | 1.713 / 53.9 | element 10 |
| 21 | -29.139 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.510407E-05 | -8.90839E-08 | 2.721332E-10 | -1.457702E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | 9.66757E-05 | 1.54736E-06 | -3.11687E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.89 | mm | 0.103 | printed | Numerical example 3, in text.md |
| f_2 | focal length | position 2 | 35.04 | mm | 0.103 | printed | Numerical example 3, in text.md |
| f_3 | focal length | position 3 | 52.88 | mm | 0.103 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm. The table calls the terms C1,
  C2 and C3.
- The table was read by an AI from the text of the patent and traced before it was taken.

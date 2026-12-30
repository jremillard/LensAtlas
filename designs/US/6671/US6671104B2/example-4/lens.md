# Wide-angle zoom lens, 11 elements, 24.83 to 48.11 mm, f/3.4 to 4.7

- lens: US6671104B2/example-4
- source: US6671104B2
- example: Numerical example 4, in text.md
- type: wide-angle zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.83 to 48.11
- f_number: 3.4 to 4.7
- half_field_deg: 41.05 to 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical instrument
using the same". It has 11 elements and 1 aspheric surface. The focal length is 24.83 to 48.11 mm at
f/3.4 to 4.7, with a half field of 41.05 to 24.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d18 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 24.83 | 3.4 | 41.05 | 22.74 | -0.5 | 2.2 | 37.76185 |
| 2 | 28 | not given | not given | 17.68 | 0.13 | 4.25 | 37.75729 |
| 3 | 48.11 | 4.7 | 24.2 | 1.13 | 4.15 | 17.2 | 37.73776 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.958 | 1.71 | 1.834 / 37.2 | element 1 |
| 2 | 16.345 | 7.75 | air |  |
| 3 | 104.983 | 1.44 | 1.71999 / 50.2 | element 2 |
| 4 | 23.54 | 0.07 | 1.52463 / 47.9 | element 3 |
| 5 | 19.858 | 4.24 | air | asphere |
| 6 | 26.635 | 3.91 | 1.80518 / 25.4 | element 4 |
| 7 | 70.691 | d7 | air |  |
| 8 | 161.83 | 2.4 | 1.6228 / 57 | element 5 |
| 9 | -68.414 | 1.9 | air |  |
| 10 | infinity | 0.7 | air | stop |
| 11 | 24.361 | 6.9 | 1.6393 / 44.9 | element 6 |
| 12 | -18.901 | 3.22 | 1.8061 / 40.9 | element 7 |
| 13 | 122.667 | 0.1 | air |  |
| 14 | 29.775 | 4.98 | 1.6968 / 55.5 | element 8 |
| 15 | -209.615 | 1.29 | 1.80518 / 25.4 | element 9 |
| 16 | 18.586 | 1.95 | air |  |
| 17 | -341.367 | 2.5 | 1.6668 / 33 | element 10 |
| 18 | -22.761 | d18 | air | diffractive |
| 19 | infinity | d19 | air |  |
| 20 | -72.897 | 1.55 | 1.51728 / 69.6 | element 11 |
| 21 | -108.822 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.432411E-05 | -6.038119E-08 | 3.22914E-11 | -5.638148E-13 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 18 | -0.000475845 | 5.59684E-08 | 1.68345E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.83 | mm | 0.1117 | printed | Numerical example 4, in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.1117 | printed | Numerical example 4, in text.md |
| f_3 | focal length | position 3 | 48.11 | mm | 0.1117 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm. The table calls the terms C1,
  C2 and C3.
- The table was read by an AI from the text of the patent and traced before it was taken.

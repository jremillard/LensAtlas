# Zoom lens for compact cameras, 5 elements, 25 to 47 mm, f/4.5 to 6.2

- lens: US6215600B1/example-6
- source: US6215600B1
- example: Numerical example 6, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 47
- f_number: 4.5 to 6.2
- half_field_deg: 34.6 to 20.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5
elements and 2 aspheric surfaces. The focal length is 25 to 47 mm at f/4.5 to 6.2, with a half field
of 34.6 to 20.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 in mm at the
  design wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 25 | 4.5 | 34.6 | 6.79 | 6.275563 |
| 2 | 31.78 | not given | not given | 4.02 | 12.90597 |
| 3 | 47 | 6.2 | 20.15 | 0.72 | 27.7633 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.88 | 1.3 | 1.575006 / 41.5 | element 1 |
| 2 | 16.403 | 1.02 | air |  |
| 3 | -15.098 | 1.6 | 1.846659 / 23.8 | element 2 |
| 4 | -24.633 | 1.1 | air |  |
| 5 | infinity | 2.33 | air | stop |
| 6 | 33.634 | 2.3 | 1.583126 / 59.4 | element 3, asphere |
| 7 | -16.927 | d7 | air | diffractive |
| 8 | -24.197 | 2.1 | 1.6691 / 55.4 | element 4 |
| 9 | -14.863 | 3.29 | air | asphere |
| 10 | -8.013 | 1.1 | 1.772499 / 49.6 | element 5 |
| 11 | -35.734 | d11 | air | diffractive, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.11939E-04 | 1.46479E-06 | -1.79522E-07 | 3.2381E-09 | 0 |
| 9 | 0 | -9.86627E-05 | -9.93546E-08 | -7.26351E-08 | 7.59055E-10 | 5.8794E-12 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 7 | -0.00123959 | 8.3075E-06 | 2.53174E-07 | -3.30477E-09 |
| 11 | 0.00169075 | -1.19685E-06 | -4.88669E-08 | 3.69246E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | Numerical example 6, in text.md |
| f_2 | focal length | position 2 | 31.78 | mm | 0.127 | printed | Numerical example 6, in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | Numerical example 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

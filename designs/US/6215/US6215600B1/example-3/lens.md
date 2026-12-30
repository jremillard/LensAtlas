# Zoom lens for compact cameras, 5 elements, 38.94 to 111.48 mm, f/5.75 to 9.7

- lens: US6215600B1/example-3
- source: US6215600B1
- example: Numerical example 3, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.94 to 111.48
- f_number: 5.75 to 9.7
- half_field_deg: 29.05 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 38.94 to 111.48 mm at f/5.75 to 9.7, with a
half field of 29.05 to 11 degrees. The table gives 3 positions.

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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 38.94 | 5.75 | 29.05 | 3.21 | 13.74 | 11.31382 |
| 2 | 70.04 | not given | not given | 10.15 | 5.55 | 35.51568 |
| 3 | 111.48 | 9.7 | 11 | 14.26 | 1 | 66.44183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.337 | 1.2 | 1.68893 / 31.1 | element 1, asphere |
| 2 | 30.703 | 0.5 | air |  |
| 3 | 13.646 | 4 | 1.518205 / 65 | element 2 |
| 4 | 45.065 | d4 | air |  |
| 5 | infinity | 2.61 | air | stop |
| 6 | -9.756 | 1 | 1.721506 / 29.2 | element 3 |
| 7 | -14.475 | 0.5 | air |  |
| 8 | 18833.42 | 3.99 | 1.583126 / 59.4 | element 4 |
| 9 | -12.523 | d9 | air | asphere |
| 10 | -13.234 | 2 | 1.487489 / 70.2 | element 5, diffractive |
| 11 | 549.527 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.935E-06 | -2.966E-08 | 1.419E-10 | -9.292E-14 |
| 9 | 0 | 6.156E-05 | 1.29E-06 | -7.837E-08 | 1.767E-09 |
| 11 | 0 | -5.51E-05 | 2.85E-07 | -1.938E-09 | 4.422E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | 0.00063541 | -7.7036E-06 | 3.0716E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.94 | mm | 0.156 | printed | Numerical example 3, in text.md |
| f_2 | focal length | position 2 | 70.04 | mm | 0.28 | printed | Numerical example 3, in text.md |
| f_3 | focal length | position 3 | 111.48 | mm | 0.446 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

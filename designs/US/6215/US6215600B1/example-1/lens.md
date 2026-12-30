# Zoom lens for compact cameras, 5 elements, 28.91 to 111.95 mm, f/5.75 to 9.7

- lens: US6215600B1/example-1
- source: US6215600B1
- example: Numerical example 1, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.91 to 111.95
- f_number: 5.75 to 9.7
- half_field_deg: 36.8 to 10.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 28.91 to 111.95 mm at f/5.75 to 9.7, with a
half field of 36.8 to 10.95 degrees. The table gives 3 positions.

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
| 1 | 28.91 | 5.75 | 36.8 | 2.35 | 13.31 | 6.152793 |
| 2 | 70 | not given | not given | 10.66 | 4.02 | 36.92602 |
| 3 | 111.95 | 9.7 | 10.95 | 13.65 | 1 | 67.05121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.538 | 1.2 | 1.721506 / 29.2 | element 1, asphere |
| 2 | 35.29 | 0.5 | air |  |
| 3 | 12.675 | 3.3 | 1.503779 / 66.8 | element 2 |
| 4 | 37.287 | d4 | air |  |
| 5 | infinity | 2.14 | air | stop |
| 6 | -8.441 | 1 | 1.743197 / 49.3 | element 3, diffractive |
| 7 | -13.638 | 0.5 | air |  |
| 8 | 186.232 | 3.13 | 1.583126 / 59.4 | element 4 |
| 9 | -10.221 | d9 | air | asphere |
| 10 | -13.234 | 2 | 1.568728 / 63.2 | element 5, diffractive |
| 11 | 153.574 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.871E-06 | -3.769E-08 | 5.046E-10 | -3.552E-12 |
| 9 | 0 | 1.14E-04 | 9.259E-07 | -2.75E-08 | 5.52E-10 |
| 11 | 0 | -5.609E-05 | 3.163E-07 | -1.264E-09 | 1.93E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -0.0012063 | 9.3488E-06 | -2.8496E-07 |
| 10 | 0.0012948 | -1.4919E-05 | 7.6357E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.91 | mm | 0.116 | printed | Numerical example 1, in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Numerical example 1, in text.md |
| f_3 | focal length | position 3 | 111.95 | mm | 0.448 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

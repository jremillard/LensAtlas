# Zoom lens for compact cameras, 5 elements, 25 to 47 mm, f/4.5 to 6

- lens: US6215600B1/example-7
- source: US6215600B1
- example: Numerical example 7, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 47
- f_number: 4.5 to 6
- half_field_deg: 34.6 to 20.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 25 to 47 mm at f/4.5 to 6, with a half field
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
| 1 | 25 | 4.5 | 34.6 | 6.79 | 6.279915 |
| 2 | 31.76 | not given | not given | 4.03 | 12.94458 |
| 3 | 47 | 6 | 20.15 | 0.72 | 27.97643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.749 | 1.3 | 1.517417 / 52.4 | element 1 |
| 2 | 18.049 | 1.08 | air |  |
| 3 | -16.066 | 1.8 | 1.846659 / 23.8 | element 2 |
| 4 | -35.089 | 0.9 | air |  |
| 5 | infinity | 2.07 | air | stop |
| 6 | 30.522 | 2.5 | 1.583126 / 59.4 | element 3, diffractive, asphere |
| 7 | -14.766 | d7 | air |  |
| 8 | -24.108 | 2 | 1.6691 / 55.4 | element 4, diffractive, asphere |
| 9 | -15.738 | 3.72 | air | asphere |
| 10 | -7.83 | 1.1 | 1.712995 / 53.8 | element 5 |
| 11 | -39.932 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.2764E-04 | 8.94366E-07 | -1.40401E-07 | 1.45866E-09 | 0 |
| 8 | 0 | -7.32508E-11 | -3.82939E-13 | -1.51103E-15 | -7.37501E-16 | 0 |
| 9 | 0 | -6.61907E-05 | -1.12234E-06 | -5.76607E-08 | 7.5481E-10 | 3.04643E-12 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 6 | -0.000457377 | 1.01456E-05 | 6.53778E-07 | -3.45252E-08 |
| 8 | 0.000676246 | -3.02685E-05 | 1.1851E-06 | -1.86918E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | Numerical example 7, in text.md |
| f_2 | focal length | position 2 | 31.76 | mm | 0.127 | printed | Numerical example 7, in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | Numerical example 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

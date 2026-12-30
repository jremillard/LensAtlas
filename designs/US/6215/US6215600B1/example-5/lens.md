# Zoom lens for compact cameras, 6 elements, 28.81 to 81.59 mm, f/3.5 to 9.9

- lens: US6215600B1/example-5
- source: US6215600B1
- example: Numerical example 5, in text.md
- type: zoom lens for compact cameras
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 81.59
- f_number: 3.5 to 9.9
- half_field_deg: 30.9 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 28.81 to 81.59 mm at f/3.5 to 9.9, with a half
field of 30.9 to 11.95 degrees. The table gives 3 positions.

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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 28.81 | 3.5 | 30.9 | 9.43 | 6.904353 |
| 2 | 49.46 | not given | not given | 3.99 | 24.686 |
| 3 | 81.59 | 9.9 | 11.95 | 1 | 52.36063 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.236 | 1.68 | 1.517417 / 52.4 | element 1 |
| 2 | 35.596 | 1.02 | air |  |
| 3 | -23.855 | 1.6 | 1.834 / 37.2 | element 2 |
| 4 | -47.753 | 3.2 | air |  |
| 5 | -23.7 | 1.2 | 1.743997 / 44.8 | element 3, asphere |
| 6 | -37.169 | 1.52 | air |  |
| 7 | 42.526 | 2.8 | 1.48749 / 70.2 | element 4 |
| 8 | -11.012 | 0 | air | diffractive, asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -73.628 | 2.08 | 1.73077 / 40.6 | element 5, asphere |
| 11 | -30.863 | 4.11 | air |  |
| 12 | -8.921 | 1.08 | 1.772499 / 49.6 | element 6 |
| 13 | -46.845 | d13 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.55663E-04 | -1.36097E-06 | -2.79056E-08 | -9.84857E-12 | -6.72819E-12 |
| 8 | 0 | -8.47132E-06 | 6.78587E-07 | -1.21289E-08 | 0 | 0 |
| 10 | 0 | 8.65536E-05 | 5.82389E-08 | 3.33795E-08 | -6.24444E-10 | 5.86015E-12 |
| 13 | 0 | 1.07415E-05 | -7.88153E-08 | 5.47962E-10 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 8 | -0.00100395 | 2.66549E-06 | 1.18927E-07 | 1.45162E-09 |
| 13 | 0.00172371 | -1.35624E-05 | 7.10899E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | Numerical example 5, in text.md |
| f_2 | focal length | position 2 | 49.46 | mm | 0.198 | printed | Numerical example 5, in text.md |
| f_3 | focal length | position 3 | 81.59 | mm | 0.326 | printed | Numerical example 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table gives the phase terms C2, C4 and C6 for surface 11. The lens has the marks for a
  diffractive surface at surface 13, and US6556357B1 prints the same terms for R13. With them on
  surface 13 the focal lengths come out as printed, on surface 11 they are 4 to 16 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.

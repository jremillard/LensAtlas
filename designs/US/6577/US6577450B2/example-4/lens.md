# Zoom lens for digital cameras, 10 elements, 7.42 to 34.94 mm, f/2.87 to 4.85

- lens: US6577450B2/example-4
- source: US6577450B2
- example: Numerical example 4, in text.md
- type: zoom lens for digital cameras
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.42 to 34.94
- f_number: 2.87 to 4.85
- half_field_deg: 31.2 to 7.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Canon Kabushiki Kaisha from the patent "Zoom lens and optical
apparatus using the same". It has 10 elements and 2 aspheric surfaces. The focal length is 7.42 to
34.94 mm at f/2.87 to 4.85, with a half field of 31.2 to 7.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.42 | 2.87 | 31.2 | 1 | 27.94 | 7.26 | 2 | 2.760509 |
| 2 | 15.28 | not given | not given | 7.02 | 12.29 | 11.49 | 4.07 | 2.763617 |
| 3 | 34.94 | 4.85 | 7.3 | 14.46 | 3.29 | 24.8 | 5.02 | 2.768062 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.447 | 5.5 | 1.51633 / 64.1 | element 1 |
| 2 | -1482.627 | d2 | air |  |
| 3 | 50.828 | 1.4 | 1.7726 / 49.6 | element 2 |
| 4 | 9.054 | 5 | air |  |
| 5 | -114.524 | 1.2 | 1.6968 / 55.5 | element 3 |
| 6 | 22.524 | 1.5 | air |  |
| 7 | 16.555 | 2.8 | 1.84666 / 23.9 | element 4 |
| 8 | 35.199 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 10.259 | 2.8 | 1.7433 / 49.3 | element 5, diffractive, asphere |
| 11 | -64.429 | 0.3 | air |  |
| 12 | 11.515 | 2.4 | 1.6968 / 55.5 | element 6 |
| 13 | 25.789 | 0.7 | 1.84666 / 23.9 | element 7 |
| 14 | 6.209 | d14 | air |  |
| 15 | 14.698 | 2.5 | 1.73077 / 40.5 | element 8, asphere |
| 16 | 61.509 | d16 | air |  |
| 17 | infinity | 1.2 | 1.6168 / 64.2 | element 9 |
| 18 | infinity | 1.68 | 1.55232 / 63.4 | element 10 |
| 19 | infinity | 0.74 | air |  |
| 20 | infinity | 0.6 | 1.55671 / 58.6 | glass block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -0.535536 | -5.70977E-05 | -7.13905E-07 | 1.58086E-08 |
| 15 | -0.71562 | 2.09196E-05 | -2.34697E-07 | 5.86021E-09 |

| surface | C2 | C4 |
|---|---|---|
| 10 | -0.00025745 | -2.2025E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.42 | mm | 0.0334 | printed | Numerical example 4, in text.md |
| f_2 | focal length | position 2 | 15.28 | mm | 0.0334 | printed | Numerical example 4, in text.md |
| f_3 | focal length | position 3 | 34.94 | mm | 0.0334 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- **Misprint corrected:** the middle focal length from 16.28 to 15.28. The lens gives 15.28 with the
  printed spaces, and the image stays in one place at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

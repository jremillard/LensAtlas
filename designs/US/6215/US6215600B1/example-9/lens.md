# Zoom lens for compact cameras, 6 elements, 23 to 52 mm, f/4 to 7

- lens: US6215600B1/example-9
- source: US6215600B1
- example: Numerical example 9, in text.md
- type: zoom lens for compact cameras
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23 to 52
- f_number: 4 to 7
- half_field_deg: 36.9 to 18.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 23 to 52 mm at f/4 to 7, with a half field of
36.9 to 18.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 23 | 4 | 36.9 | 7.43 | 5.9858 |
| 2 | 31.95 | not given | not given | 4.06 | 14.88462 |
| 3 | 52 | 7 | 18.35 | 0.72 | 34.80131 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.29 | 1.3 | 1.575006 / 41.5 | element 1 |
| 2 | 13.656 | 0.82 | air |  |
| 3 | -37.73 | 0.95 | 1.743997 / 44.8 | element 2 |
| 4 | 265.542 | 1.3 | air | asphere |
| 5 | infinity | 1.58 | air | stop |
| 6 | 32.042 | 0.9 | 1.84666 / 23.8 | element 3 |
| 7 | 18.93 | 0.57 | air |  |
| 8 | 21.956 | 2.7 | 1.572501 / 57.8 | element 4 |
| 9 | -9.471 | d9 | air | diffractive, asphere |
| 10 | -20.573 | 2 | 1.73077 / 40.6 | element 5 |
| 11 | -13.576 | 3.27 | air | asphere |
| 12 | -8.141 | 1.1 | 1.772499 / 49.6 | element 6 |
| 13 | -52.484 | d13 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 2.55577E-04 | 6.37879E-06 | 1.17157E-08 | 0 |
| 9 | 0 | -2.50723E-08 | 6.53118E-05 | -1.52688E-06 | 4.85868E-08 | 0 |
| 11 | 0 | 0 | -5.7981E-05 | -1.14126E-06 | -2.68089E-08 | 2.53796E-10 |
| 13 | 0 | -1.75606E-08 | -2.67453E-05 | 7.40356E-07 | -5.12038E-09 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 9 | -0.00109512 | -1.17823E-05 | 4.78071E-07 | 0 |
| 13 | 0.00162227 | -1.02612E-05 | 1.82451E-08 | 3.69589E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23 | mm | 0.092 | printed | Numerical example 9, in text.md |
| f_2 | focal length | position 2 | 31.95 | mm | 0.128 | printed | Numerical example 9, in text.md |
| f_3 | focal length | position 3 | 52 | mm | 0.208 | printed | Numerical example 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

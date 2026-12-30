# Zoom lens for compact cameras, 6 elements, 24 to 46 mm, f/3.5 to 6.2

- lens: US6215600B1/example-8
- source: US6215600B1
- example: Numerical example 8, in text.md
- type: zoom lens for compact cameras
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 46
- f_number: 3.5 to 6.2
- half_field_deg: 35.7 to 20.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 24 to 46 mm at f/3.5 to 6.2, with a half field
of 35.7 to 20.55 degrees. The table gives 3 positions.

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
| 1 | 24 | 3.5 | 35.7 | 6.59 | 6.554969 |
| 2 | 30.7 | not given | not given | 3.95 | 13.19917 |
| 3 | 46 | 6.2 | 20.55 | 0.8 | 28.39678 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.183 | 1.2 | 1.517417 / 52.4 | element 1 |
| 2 | 15.038 | 0.79 | air |  |
| 3 | -55.298 | 0.95 | 1.6779 / 55.3 | element 2 |
| 4 | 190.585 | 1 | air | asphere |
| 5 | infinity | 1.72 | air | stop |
| 6 | 42.751 | 0.9 | 1.84666 / 23.8 | element 3 |
| 7 | 18.983 | 0.91 | air |  |
| 8 | 23.562 | 2.7 | 1.603112 / 60.7 | element 4 |
| 9 | -10.171 | d9 | air | diffractive, asphere |
| 10 | -23.997 | 2 | 1.647689 / 33.8 | element 5 |
| 11 | -15.388 | 3.65 | air | asphere |
| 12 | -8.141 | 1.1 | 1.712995 / 53.9 | element 6 |
| 13 | -62.473 | d13 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 3.03785E-04 | -4.96896E-08 | 2.17463E-07 | 0 |
| 9 | 0 | -2.50723E-08 | 1.70205E-10 | 3.51108E-13 | 6.47271E-16 | 0 |
| 11 | 0 | 0 | -8.68396E-05 | 4.77609E-08 | -3.01109E-08 | 3.56443E-11 |
| 13 | 0 | -1.75606E-08 | 1.30383E-10 | 8.18777E-13 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 9 | -0.000616106 | -3.44559E-06 | 3.16771E-07 | -8.71789E-09 |
| 13 | 0.000883247 | -9.06727E-06 | 5.11044E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | Numerical example 8, in text.md |
| f_2 | focal length | position 2 | 30.7 | mm | 0.123 | printed | Numerical example 8, in text.md |
| f_3 | focal length | position 3 | 46 | mm | 0.184 | printed | Numerical example 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

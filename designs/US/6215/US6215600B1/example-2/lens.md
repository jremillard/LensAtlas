# Zoom lens for compact cameras, 5 elements, 38.92 to 125.94 mm, f/5.75 to 8

- lens: US6215600B1/example-2
- source: US6215600B1
- example: Numerical example 2, in text.md
- type: zoom lens for compact cameras
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.92 to 125.94
- f_number: 5.75 to 8
- half_field_deg: 29.05 to 9.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 38.92 to 125.94 mm at f/5.75 to 8, with a half
field of 29.05 to 9.75 degrees. The table gives 3 positions.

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
| 1 | 38.92 | 5.75 | 29.05 | 1.65 | 13.54 | 11.02746 |
| 2 | 80.04 | not given | not given | 8.29 | 4.67 | 41.50835 |
| 3 | 125.94 | 8 | 9.75 | 11.22 | 1 | 74.42005 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.122 | 1.2 | 1.901354 / 31.6 | element 1, asphere |
| 2 | 39.271 | 0.5 | air |  |
| 3 | 13.476 | 4.75 | 1.487489 / 70.2 | element 2 |
| 4 | 75.872 | d4 | air |  |
| 5 | infinity | 3.76 | air | stop |
| 6 | -8.441 | 1 | 1.754998 / 52.3 | element 3, diffractive |
| 7 | -12.549 | 0.5 | air |  |
| 8 | -63.218 | 2.87 | 1.583126 / 59.4 | element 4 |
| 9 | -10.468 | d9 | air | asphere |
| 10 | -13.234 | 2 | 1.522493 / 59.8 | element 5, diffractive |
| 11 | 429.825 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.149E-06 | -5.861E-08 | 1.156E-09 | -1.044E-11 |
| 9 | 0 | 7.123E-05 | 1.339E-06 | -5.465E-08 | 1.235E-09 |
| 11 | 0 | -4.342E-05 | 1.892E-07 | -1.067E-09 | 2.132E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 6 | -0.0010303 | 1.0769E-05 | -4.1616E-07 |
| 10 | 0.0012178 | -9.1915E-06 | 4.83E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.92 | mm | 0.156 | printed | Numerical example 2, in text.md |
| f_2 | focal length | position 2 | 80.04 | mm | 0.32 | printed | Numerical example 2, in text.md |
| f_3 | focal length | position 3 | 125.94 | mm | 0.504 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

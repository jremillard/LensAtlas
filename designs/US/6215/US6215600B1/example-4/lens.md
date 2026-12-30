# Zoom lens for compact cameras, 6 elements, 28.8 to 81.6 mm, f/3.8 to 10.8

- lens: US6215600B1/example-4
- source: US6215600B1
- example: Numerical example 4, in text.md
- type: zoom lens for compact cameras
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 81.6
- f_number: 3.8 to 10.8
- half_field_deg: 30.95 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 28.8 to 81.6 mm at f/3.8 to 10.8, with a half
field of 30.95 to 11.95 degrees. The table gives 3 positions.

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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 28.8 | 3.8 | 30.95 | 9.52 | 6.230927 |
| 2 | 49.48 | not given | not given | 4.1 | 23.84689 |
| 3 | 81.6 | 10.8 | 11.95 | 1.12 | 51.34465 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.531 | 1.56 | 1.517417 / 52.4 | element 1 |
| 2 | 38.386 | 1.02 | air |  |
| 3 | -23.795 | 1.44 | 1.834 / 37.2 | element 2 |
| 4 | -66.9 | 2.1 | air |  |
| 5 | -24.802 | 1.2 | 1.58306 / 30.2 | element 3, asphere |
| 6 | -35.241 | 2.35 | air |  |
| 7 | 41.325 | 2.56 | 1.48749 / 70.2 | element 4, diffractive, asphere |
| 8 | -11.265 | 0.72 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -45.826 | 2.24 | 1.49171 / 57.4 | element 5, asphere |
| 11 | -22.018 | 4.22 | air | diffractive, asphere |
| 12 | -8.722 | 1.08 | 1.772499 / 49.6 | element 6 |
| 13 | -36.477 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.34789E-04 | -1.5836E-06 | -1.78761E-08 | 1.10032E-09 | -6.7252E-12 |
| 7 | 0 | -2.85904E-05 | -1.95252E-07 | -1.66452E-08 | 0 | 0 |
| 10 | 0 | 6.86886E-05 | 1.20454E-06 | 5.42222E-08 | -1.17587E-09 | 9.44691E-12 |
| 11 | 0 | 2.8065E-06 | -1.85905E-07 | 1.34134E-09 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 7 | -0.000957314 | 8.95657E-06 | 1.03754E-07 |
| 11 | 0.00151659 | -2.8692E-05 | 3.77816E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Numerical example 4, in text.md |
| f_2 | focal length | position 2 | 49.48 | mm | 0.198 | printed | Numerical example 4, in text.md |
| f_3 | focal length | position 3 | 81.6 | mm | 0.326 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

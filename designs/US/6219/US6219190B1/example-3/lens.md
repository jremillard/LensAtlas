# Zoom lens, 7 elements, 23.9 to 67.55 mm, f/4.6 to 10.2

- lens: US6219190B1/example-3
- source: US6219190B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.9 to 67.55
- f_number: 4.6 to 10.2
- half_field_deg: 35.9 to 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces, two of them with a diffractive structure. The focal length is 23.9 to 67.55 mm at f/4.6 to
10.2, with a half field of 35.9 to 14.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order, so in radians 2π φ / 0.0005876. At another wavelength λ the
  path is φ λ / 0.5876. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 23.9 | 4.6 | 35.9 | 9.79 | 5.0655 |
| 2 | 40.13 | not given | not given | 4.41 | 20.5274 |
| 3 | 67.55 | 10.2 | 14.35 | 1.2 | 46.9798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -247.607 | 1.81 | 1.847 / 23.8 | element 1 |
| 2 | -40.615 | 0.89 | air |  |
| 3 | -16.93 | 1.5 | 1.766092 / 50 | element 2 |
| 4 | 221.135 | 0.77 | air | asphere |
| 5 | -135.059 | 3.93 | 1.4984 / 68.8 | element 3 |
| 6 | -6.301 | 1 | 1.835069 / 35.5 | element 4 |
| 7 | -10.087 | 0.2 | air |  |
| 8 | -54.743 | 2.36 | 1.487 / 70.2 | element 5 |
| 9 | -9.231 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -209.118 | 3 | 1.752368 / 26.8 | element 6, asphere, diffractive |
| 12 | -42.068 | 4 | air | asphere, diffractive |
| 13 | -9.034 | 1.7 | 1.804 / 46.6 | element 7 |
| 14 | -63.685 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -428.326 | 2.99959E-04 | 3.54916E-06 | -1.89271E-08 | 3.34995E-09 |
| 11 | 0 | 1.0689E-04 | -1.2273E-06 | 5.8313E-08 | -4.1259E-10 |
| 12 | 0 | 3.3078E-05 | -1.7577E-06 | 3.0062E-08 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 11 | -3.06910E-03 | 1.62120E-05 | -6.15870E-07 |
| 12 | 3.64800E-03 | -2.88170E-05 | 7.97600E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length without the diffractive terms | position 1 | 23.9 | mm | 0.0956 | printed | lens table of Example 3 in text.md |
| f_2 | focal length without the diffractive terms | position 2 | 40.13 | mm | 0.161 | printed | lens table of Example 3 in text.md |
| f_3 | focal length without the diffractive terms | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the printed values, and the fields that go with them, fit the lens without its
  diffractive terms. With them it is 23.71, 40.05 and 68.00 mm. The last thickness is the paraxial
  focus with the diffractive terms.
- Diffractive terms: the sign convention is the usual one. The text says that the first diffractive
  surface is positive and has a negative C2, and real rays focus best so.
- The exponent of C4 of surface 12 is torn off in the text ("C4 = -2.88170e - C6 = 7.97600e - 07
  05"). It is e-05.

# Zoom lens, 16 elements, 17.7 to 34.5 mm, f/2.9 to 3

- lens: US6639721B2/example-2
- source: US6639721B2
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.7 to 34.5
- f_number: 2.9 to 3
- half_field_deg: 50.7 to 32.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 16 elements and 2 aspheric surfaces. The focal length is 17.7 to 34.5 mm at f/2.9
to 3, with a half field of 50.7 to 32.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d19 | d30 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.7 | 2.9 | 50.7 | 18.95 | 0.73 | 7.84 | 0 | 39.4739 |
| 2 | 28.34 | not given | not given | 4.87 | 6.09 | 2.48 | 11.07 | 39.47399 |
| 3 | 34.5 | 3 | 32.1 | 1.12 | 8.56 | 0.01 | 17.84 | 39.48522 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.97 | 2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.347 | 14.65 | air |  |
| 3 | -78.948 | 1.2 | 1.874 / 35.3 | element 2 |
| 4 | 101.103 | 1.7 | air |  |
| 5 | 416.314 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 84.859 | 4 | 1.74077 / 27.8 | element 4 |
| 7 | -147.377 | d7 | air |  |
| 8 | 82.834 | 1 | 1.834 / 37.2 | element 5 |
| 9 | 25.3 | 4.45 | 1.497 / 81.5 | element 6 |
| 10 | -125.818 | 0.15 | air |  |
| 11 | 35.624 | 4.35 | 1.71999 / 50.2 | element 7 |
| 12 | -73.358 | d12 | air |  |
| 13 | infinity | 2.51 | air | stop |
| 14 | -55.47 | 1.2 | 1.81554 / 44.4 | element 8 |
| 15 | 115.507 | 2.06 | air |  |
| 16 | -38.98 | 2.2 | 1.6968 / 55.5 | element 9 |
| 17 | 27.996 | 4.2 | 1.84666 / 23.9 | element 10 |
| 18 | -101.029 | 1.5 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 25.853 | 4.5 | 1.51742 / 52.4 | element 11 |
| 21 | 300 | 4.5 | 1.72 / 43.7 | element 12, diffractive |
| 22 | -35.872 | 0.2 | air |  |
| 23 | -32.782 | 1.1 | 1.84666 / 23.9 | element 13 |
| 24 | -95.047 | 0.2 | air |  |
| 25 | 51.695 | 1 | 1.84666 / 23.9 | element 14 |
| 26 | 22.492 | 0.59 | air |  |
| 27 | 24.543 | 9.2 | 1.497 / 81.5 | element 15 |
| 28 | -28.284 | 0.5 | air |  |
| 29 | -30.991 | 1.3 | 1.8061 / 40.9 | element 16 |
| 30 | -60.141 | d30 | air | asphere |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.895496E-06 | -4.217743E-09 | 4.529298E-12 | 4.344869E-15 | -3.344735E-18 | 0 |
| 30 | 0 | 1.405727E-05 | 3.449989E-08 | -3.21689E-10 | 3.997547E-12 | -1.93997E-14 | 3.685435E-17 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 21 | -2.57605E-04 | 2.77549E-07 | -3.32546E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.7 | mm | 0.0708 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 28.34 | mm | 0.113 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- A plane surface without glass behind the stop group (printed as radius 0) is kept, as in the
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.

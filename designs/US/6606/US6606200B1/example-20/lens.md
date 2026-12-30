# Zoom lens, 16 elements, 3.56 to 104.66 mm, f/1.66 to 3.88

- lens: US6606200B1/example-20
- source: US6606200B1
- example: Numerical example 20, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.56 to 104.66
- f_number: 1.66 to 3.88
- half_field_deg: 34 to 1.31
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 16 elements with 2 aspheric surfaces. The focal length is 3.56 to
104.66 mm at f/1.66 to 3.88, with a half field of 34 to 1.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, taken as the d line (587.6 nm), first order. At another wavelength λ the path is φ λ /
  0.5876. A negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is
  the power of r.

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.56 | 1.66 | 34 | 0.95 | 37.66 | 2.7 | 12.18 | 5.16909 |
| 2 | 18.21 | not given | not given | 24.05 | 14.57 | 8 | 6.88 | 5.171497 |
| 3 | 104.66 | 3.88 | 1.31 | 37.62 | 1 | 2.7 | 12.18 | 5.153672 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.068 | 1.5 | 1.84666 / 23.8 |  |
| 2 | 34.779 | 1.74 | air |  |
| 3 | 60.82 | 3.2 | 1.51633 / 64.2 | diffractive |
| 4 | -439.925 | 0.2 | air |  |
| 5 | 28.943 | 4.2 | 1.60311 / 60.6 |  |
| 6 | 376.672 | d6 | air |  |
| 7 | 56.894 | 0.7 | 1.883 / 40.8 |  |
| 8 | 6.754 | 3.33 | air |  |
| 9 | -14.112 | 0.6 | 1.834 / 37.2 |  |
| 10 | 132.515 | 0.79 | air |  |
| 11 | 20.03 | 2.5 | 1.84666 / 23.8 |  |
| 12 | -14.101 | 0.6 | 1.834 / 37.2 |  |
| 13 | 207.98 | d13 | air |  |
| 14 | infinity | 1.4 | air | stop |
| 15 | 213.965 | 2.4 | 1.6968 / 55.5 |  |
| 16 | -18.908 | 0.15 | air |  |
| 17 | 20.264 | 3.9 | 1.60311 / 60.6 |  |
| 18 | -13.923 | 0.65 | 1.84666 / 23.8 |  |
| 19 | -42.612 | d19 | air |  |
| 20 | -13.505 | 2 | 1.69895 / 30.5 |  |
| 21 | -8.225 | 1.6 | 1.58913 / 61.2 |  |
| 22 | 19.466 | d22 | air | asphere |
| 23 | 56.781 | 2.8 | 1.58144 / 40.8 |  |
| 24 | -17.408 | 0.15 | air |  |
| 25 | 15.052 | 0.6 | 1.84666 / 23.8 |  |
| 26 | 7.237 | 0 | 1.58913 / 61.2 |  |
| 27 | 7.237 | 4.1 | 1.58913 / 61.2 |  |
| 28 | -85 | 2 | air | asphere |
| 29 | infinity | 3.7 | 1.51633 / 64.2 | filter or cover glass |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 22 | 2.02773 | -8.66612E-05 | -2.7906E-06 | 5.86076E-08 |
| 28 | -273.171 | -8.56556E-06 | 2.21959E-06 | -9.42222E-09 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -7.6135E-05 | -2.32043E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.56 | mm | 0.0142 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 18.21 | mm | 0.0728 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 104.66 | mm | 0.419 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 26 and 27 have the space 0: the two lenses are cemented.
- The table was read by an AI from the text of the patent and traced before it was taken.

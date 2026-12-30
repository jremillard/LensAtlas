# Zoom lens, 8 elements, 4.19 to 41.75 mm, f/1.85 to 2.45

- lens: US6606200B1/example-15
- source: US6606200B1
- example: Numerical example 15, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.19 to 41.75
- f_number: 1.85 to 2.45
- half_field_deg: 29.8 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 8 elements with 4 aspheric surfaces. The focal length is 4.19 to
41.75 mm at f/1.85 to 2.45, with a half field of 29.8 to 3.3 degrees. The table gives 3 positions.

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
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 1.85 | 29.8 | 0.5 | 12 | 5.67 | 4.954154 |
| 2 | 13.5 | not given | not given | 7.32 | 5.18 | 3.44 | 7.181679 |
| 3 | 41.75 | 2.45 | 3.3 | 11.68 | 0.82 | 7.53 | 3.092784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.059 | 0.7 | 1.84666 / 23.8 | asphere |
| 2 | 12.399 | 0.1 | air |  |
| 3 | 12.343 | 4.6 | 1.6968 / 55.5 |  |
| 4 | -115.928 | d4 | air | diffractive |
| 5 | 20.044 | 0.5 | 1.83481 / 42.7 |  |
| 6 | 4.936 | 2.2 | air | asphere |
| 7 | -6.451 | 0.7 | 1.60311 / 60.7 | diffractive |
| 8 | -26.325 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 4.702 | 2.7 | 1.58313 / 59.4 | asphere |
| 11 | -254.183 | 0.08 | air |  |
| 12 | 7.971 | 0.55 | 1.84666 / 23.8 |  |
| 13 | 4.274 | d13 | air |  |
| 14 | 7.324 | 2.4 | 1.48749 / 70.2 | asphere |
| 15 | -7.852 | 0.5 | 1.84666 / 23.8 |  |
| 16 | -9.884 | 0.75 | air |  |
| 17 | infinity | 3.27 | 1.51633 / 64.2 | filter or cover glass |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.763654 | 8.96265E-06 | 3.99567E-09 | 0 | 0 |
| 6 | -0.193285 | 1.97008E-04 | 1.70009E-05 | 0 | 0 |
| 10 | -1.23635 | 5.72033E-04 | 4.16392E-06 | -4.05099E-07 | 1.412E-08 |
| 14 | -2.64097 | -5.22539E-05 | 2.27981E-05 | -1.19783E-06 | 2.91817E-08 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -1.13061E-03 | 6.25966E-06 |
| 7 | 8.67646E-03 | -1.66169E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 41.75 | mm | 0.167 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6, A3, is printed "1.70009 x 10" and surface 14, A3, "2.27981 x 10", both without the
  exponent. They are read as 10^-5, the power of example 16.
- C1 of surface 7 is printed with a minus sign. With the plus sign, as in all other examples with a
  diffractive surface in the second group, the focal lengths come out within 0.1 percent; so it is
  given with plus.
- The table was read by an AI from the text of the patent and traced before it was taken.

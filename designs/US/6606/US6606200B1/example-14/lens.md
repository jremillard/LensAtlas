# Zoom lens, 9 elements, 4.19 to 41.78 mm, f/1.85 to 2.37

- lens: US6606200B1/example-14
- source: US6606200B1
- example: Numerical example 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.19 to 41.78
- f_number: 1.85 to 2.37
- half_field_deg: 29.8 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 9 elements with 3 aspheric surfaces. The focal length is 4.19 to
41.78 mm at f/1.85 to 2.37, with a half field of 29.8 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 1.85 | 29.8 | 0.52 | 11.95 | 5.45 | 5.784906 |
| 2 | 14.07 | not given | not given | 7.32 | 5.15 | 2.36 | 8.874308 |
| 3 | 41.78 | 2.37 | 3.3 | 11.66 | 0.8 | 5.37 | 5.887547 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.921 | 0.7 | 1.84666 / 23.8 | asphere |
| 2 | 11.3 | 4.9 | 1.6968 / 55.5 |  |
| 3 | -263.343 | d3 | air | diffractive |
| 4 | 11.229 | 0.5 | 1.83481 / 42.7 |  |
| 5 | 3.919 | 2.44 | air |  |
| 6 | -5.438 | 0.5 | 1.67003 / 47.3 |  |
| 7 | 5.605 | 1.8 | 1.84666 / 23.8 |  |
| 8 | 350.015 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.13 | 3.02 | 1.58313 / 59.4 | asphere |
| 11 | -2039.298 | 0.08 | air |  |
| 12 | 7.029 | 0.55 | 1.84666 / 23.8 |  |
| 13 | 4.337 | d13 | air |  |
| 14 | 8.962 | 2.09 | 1.58313 / 59.4 | asphere |
| 15 | -9.351 | 0.5 | 1.84666 / 23.8 |  |
| 16 | -15.459 | 0.75 | air |  |
| 17 | infinity | 3.27 | 1.51633 / 64.2 | filter or cover glass |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.534084 | 6.74185E-06 | -9.64841E-09 | 2.4336E-10 | 0 |
| 10 | -1.31216 | 4.96251E-04 | -2.61862E-07 | 3.09567E-08 | 1.87661E-09 |
| 14 | -0.197016 | -2.58615E-04 | 2.43614E-08 | 4.02213E-07 | -1.92905E-08 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -6.49067E-04 | 3.43622E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 14.07 | mm | 0.0563 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 41.78 | mm | 0.167 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second focal length is printed 4.07; the lens gives 14.07.
- Misprint corrected: A3 and A4 of surface 14 are printed "2.43614 x 10^-3" and "4.02213 x 10^-3".
  No light would pass with them. The powers -8 and -7 give a sharp picture at both ends; -7 for the
  first one is nearly as good, so the smaller term is uncertain.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 9 elements, 4 to 38.78 mm, f/1.85 to 2.56

- lens: US6606200B1/example-9
- source: US6606200B1
- example: Numerical example 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 38.78
- f_number: 1.85 to 2.56
- half_field_deg: 30.95 to 3.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 9 elements with 2 aspheric surfaces. The focal length is 4 to 38.78
mm at f/1.85 to 2.56, with a half field of 30.95 to 3.54 degrees. The table gives 3 positions.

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
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.85 | 30.95 | 0.54 | 10.06 | 5.68 | 4.075964 |
| 2 | 12.2 | not given | not given | 6.19 | 4.41 | 3.16 | 6.589956 |
| 3 | 38.78 | 2.56 | 3.54 | 9.8 | 0.8 | 7.11 | 2.656055 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.653 | 0.7 | 1.84666 / 23.8 |  |
| 2 | 11.925 | 4.1 | 1.72 / 50.3 |  |
| 3 | 606.409 | 0.17 | air |  |
| 4 | 13.325 | 2.25 | 1.7859 / 44.2 |  |
| 5 | 47.005 | d5 | air |  |
| 6 | 29.83 | 0.5 | 1.883 / 40.8 |  |
| 7 | 3.829 | 1.96 | air |  |
| 8 | -5.652 | 0.5 | 1.66672 / 48.3 |  |
| 9 | 5.351 | 1.55 | 1.84666 / 23.8 |  |
| 10 | -51.16 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 4.789 | 3 | 1.58313 / 59.4 | asphere |
| 13 | -24.852 | 0.2 | air |  |
| 14 | 7.124 | 0.55 | 1.84666 / 23.8 |  |
| 15 | 4.107 | d15 | air |  |
| 16 | 7.078 | 1.8 | 1.48749 / 70.2 | asphere |
| 17 | -34.049 | 0.75 | air | diffractive |
| 18 | infinity | 3.25 | 1.51633 / 64.2 | filter or cover glass |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.35778 | 3.254E-04 | -1.04863E-07 | -1.05177E-07 |
| 16 | -1.61439 | 9.50952E-05 | -3.90335E-05 | 2.22719E-06 |

| surface | C2 | C4 |
|---|---|---|
| 17 | -2.91225E-03 | -9.61959E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.016 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 12.2 | mm | 0.0488 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 38.78 | mm | 0.155 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of spaces and the lists of surfaces count differently: the spaces called d11 and d16 are
  10 and 15 of the lens table.
- The table was read by an AI from the text of the patent and traced before it was taken.

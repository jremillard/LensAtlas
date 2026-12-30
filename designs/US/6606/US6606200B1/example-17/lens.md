# Zoom lens, 8 elements, 4.19 to 41.89 mm, f/1.85 to 2.81

- lens: US6606200B1/example-17
- source: US6606200B1
- example: Numerical example 17, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.19 to 41.89
- f_number: 1.85 to 2.81
- half_field_deg: 30.3 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 8 elements with 2 aspheric surfaces. The focal length is 4.19 to
41.89 mm at f/1.85 to 2.81, with a half field of 30.3 to 3.35 degrees. The table gives 3 positions.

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
| 1 | 4.19 | 1.85 | 30.3 | 0.7 | 11.95 | 6.22 | 3.945251 |
| 2 | 22.02 | not given | not given | 9.4 | 3.25 | 2.5 | 7.65035 |
| 3 | 41.89 | 2.81 | 3.35 | 11.85 | 0.8 | 6.2 | 3.937787 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.051 | 2.8 | 1.51633 / 64.2 |  |
| 2 | -95.964 | 0.17 | air | diffractive |
| 3 | 14.187 | 2.6 | 1.51633 / 64.2 |  |
| 4 | 61.567 | d4 | air |  |
| 5 | 50.589 | 0.5 | 1.72 / 50.3 |  |
| 6 | 4.533 | 2.17 | air |  |
| 7 | -5.516 | 0.5 | 1.53172 / 48.8 | diffractive |
| 8 | -19.22 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.044 | 3.02 | 1.58313 / 59.4 | asphere |
| 11 | -77.651 | 0.08 | air |  |
| 12 | 6.832 | 0.55 | 1.84666 / 23.8 |  |
| 13 | 4.35 | d13 | air |  |
| 14 | 9.425 | 2.09 | 1.58313 / 59.4 | asphere |
| 15 | -6.413 | 0.5 | 1.84666 / 23.8 |  |
| 16 | -12.465 | 1.5 | air |  |
| 17 | infinity | 3.27 | 1.51633 / 64.2 | filter or cover glass |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1.35672 | 4.42384E-04 | 1.54512E-07 | -5.2535E-09 | -2.8764E-10 |
| 14 | -1.65726 | -8.73147E-05 | -2.54226E-07 | 7.20396E-07 | -5.63081E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -1.58547E-03 | 3.74388E-06 | -2.07446E-09 | 2.71374E-11 |
| 7 | 9.12449E-03 | -4.40286E-04 | 4.76936E-05 | -5.12756E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 22.02 | mm | 0.0881 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 41.89 | mm | 0.168 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 8 is printed -12.444. With it the focal lengths are 2 to 7 percent off.
  No other single number repairs them; with -19.22, calculated from the tele end, all three come out
  within 0.11 percent.
- Space 8 is printed 1.53 in the lens table and variable in the table of spaces, which is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

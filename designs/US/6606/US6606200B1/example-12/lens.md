# Zoom lens, 8 elements, 4.2 to 40.45 mm, f/1.85 to 2.99

- lens: US6606200B1/example-12
- source: US6606200B1
- example: Numerical example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 40.45
- f_number: 1.85 to 2.99
- half_field_deg: 29.7 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 8 elements with 6 aspheric surfaces. The focal length is 4.2 to
40.45 mm at f/1.85 to 2.99, with a half field of 29.7 to 3.4 degrees. The table gives 3 positions.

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
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 1.85 | 29.7 | 0.5 | 10.15 | 3.77 | 1.29 | 2.506288 |
| 2 | 14.11 | not given | not given | 6.64 | 4.01 | 2.25 | 2.81 | 2.507353 |
| 3 | 40.45 | 2.99 | 3.4 | 10.25 | 0.4 | 4.27 | 0.8 | 2.483476 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.826 | 0.7 | 1.84666 / 23.8 | asphere |
| 2 | 11.065 | 5 | 1.6968 / 55.5 |  |
| 3 | -452.289 | d3 | air | diffractive |
| 4 | 14.494 | 0.6 | 1.83481 / 42.7 |  |
| 5 | 4.259 | 2.45 | air | asphere |
| 6 | -5.278 | 0.6 | 1.70154 / 41.2 | diffractive |
| 7 | -16.464 | d7 | air |  |
| 8 | 7.992 | 1.9 | 1.48749 / 70.2 | asphere |
| 9 | -21.479 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 6.763 | 0.5 | 1.92286 / 18.9 |  |
| 12 | 4.584 | 2.53 | 1.58913 / 61.2 |  |
| 13 | -10.112 | d13 | air | asphere |
| 14 | -17.242 | 0.7 | 1.6691 / 55.2 | asphere |
| 15 | 36.396 | 0.75 | air | asphere |
| 16 | infinity | 3.5 | 1.51633 / 64.2 | filter or cover glass |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.242 | -5.543E-06 | -1.131E-08 | 0 | 0 |
| 5 | -1.365 | 2.154E-03 | 5.464E-05 | 1.249E-06 | 0 |
| 8 | 0.04818 | -6.609E-04 | 2.47E-06 | -5.911E-07 | 1.261E-08 |
| 13 | -18.91 | -7.086E-04 | 3.815E-05 | 1.338E-06 | -2.642E-07 |
| 14 | -158.8 | 3.217E-03 | -2.359E-04 | 2.097E-05 | 0 |
| 15 | 125.9 | 6.517E-03 | -6.629E-04 | 6.746E-05 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 3 | -1.422E-03 | 7.878E-06 |
| 6 | 1.133E-02 | -2.092E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 14.11 | mm | 0.0564 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 40.45 | mm | 0.162 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

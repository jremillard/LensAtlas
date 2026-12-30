# Zoom lens, 8 elements, 1 to 2.48 mm, f/2.83 to 4.2

- lens: US6308011B1/example-13
- source: US6308011B1
- example: Numerical example 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.48
- f_number: 2.83 to 4.2
- half_field_deg: 36.69 to 16.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 8 elements with 2 aspheric surfaces. The focal length is 1 to 2.48 mm at f/2.83 to
4.2, with a half field of 36.69 to 16.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/5
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.83 | 36.69 | 3.13 | 0.99 | 0.3143481 |
| 2 | 1.93 | not given | not given | 1.04 | 2.13 | 0.5339022 |
| 3 | 2.48 | 4.2 | 16.7 | 0.52 | 2.89 | 0.6853767 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6628 | 0.1739 | 1.7433 / 49.2 | asphere |
| 2 | 1.7259 | 0.5837 | air |  |
| 3 | 26.0395 | 0.149 | 1.6968 / 55.5 |  |
| 4 | 1.546 | 0.3229 | air |  |
| 5 | 2.0099 | 0.4223 | 1.84666 / 23.8 |  |
| 6 | 4.0564 | d6 | air |  |
| 7 | infinity | 0.0994 | air | stop |
| 8 | 1.0506 | 0.4223 | 1.834 / 37.2 |  |
| 9 | -21.937 | 0.0472 | air |  |
| 10 | -2.9576 | 0.1242 | 1.76182 / 26.5 |  |
| 11 | 0.9251 | 0.1292 | air |  |
| 12 | 2.6706 | 0.3477 | 1.6968 / 55.5 |  |
| 13 | -2.5424 | d13 | air |  |
| 14 | 2.5056 | 0.1242 | 1.834 / 37.2 |  |
| 15 | 1.6368 | 0.5216 | 1.58313 / 59.4 |  |
| 16 | -15.3074 | 0.2484 | air | asphere |
| 17 | infinity | 0.8694 | 1.51633 / 64.1 | filter or cover glass |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.65225E-02 | -2.40186E-03 | 1.19204E-03 |
| 16 | 0 | 1.48893E-02 | 2.63343E-04 | -6.89762E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 13 in text.md |
| f_2 | focal length | position 2 | 1.93 | mm | 0.00772 | printed | lens table of numerical example 13 in text.md |
| f_3 | focal length | position 3 | 2.48 | mm | 0.00992 | printed | lens table of numerical example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

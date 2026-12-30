# Zoom lens, 10 elements, 1 to 9.45 mm, f/1.67 to 2.87

- lens: US5612825A/example-9
- source: US5612825A
- example: Numerical example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.45
- f_number: 1.67 to 2.87
- half_field_deg: 26.2 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with 1
aspheric surface. The focal length is 1 to 9.45 mm at f/1.67 to 2.87, with a half field of 26.2 to 3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.67 | 26.2 | 0.13 | 3.18 | 1.54 | 0.8820795 |
| 2 | 1.67 | not given | not given | 1.08 | 2.23 | 1.16 | 1.258443 |
| 3 | 9.45 | 2.87 | 3 | 3.09 | 0.22 | 1.54 | 0.8776119 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9079 | 0.1538 | 1.80518 / 25.4 |  |
| 2 | 3.9954 | 0.6923 | 1.51633 / 64.1 |  |
| 3 | -8.953 | 0.0308 | air |  |
| 4 | 3.0909 | 0.4154 | 1.7432 / 49.3 |  |
| 5 | 6.5289 | d5 | air |  |
| 6 | 2.6633 | 0.0769 | 1.883 / 40.8 |  |
| 7 | 1.0506 | 0.5449 | air |  |
| 8 | -1.2539 | 0.0769 | 1.60311 / 60.7 |  |
| 9 | 1.5837 | 0.2769 | 1.84666 / 23.9 |  |
| 10 | 44.1727 | d10 | air |  |
| 11 | infinity | 0.18 | air | stop |
| 12 | 2.5707 | 0.5385 | 1.58313 / 59.4 | asphere |
| 13 | -7.1394 | d13 | air |  |
| 14 | 3.9879 | 0.1077 | 1.84666 / 23.8 |  |
| 15 | 1.5878 | 0.5385 | 1.48749 / 70.2 |  |
| 16 | -6.0985 | 0.0231 | air |  |
| 17 | 3.9615 | 0.3077 | 1.48749 / 70.2 |  |
| 18 | -5.7702 | 0.7692 | air |  |
| 19 | infinity | 0.7692 | 1.51633 / 64.1 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.288376 | -1.72687E-02 | 3.96643E-04 | -1.31636E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 9 in text.md |
| f_2 | focal length | position 2 | 1.67 | mm | 0.00668 | printed | lens table of numerical example 9 in text.md |
| f_3 | focal length | position 3 | 9.45 | mm | 0.0378 | printed | lens table of numerical example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table is divided by the shortest focal length, but the printed aspheric terms are not:
  they belong to a lens 6.5 times larger. All thicknesses times 6.5 are round numbers, and only near
  this factor does the light come together at the short end (as printed the blur is 30 to 60 times
  larger). So A4, A6, A8 were multiplied by the 3rd, 5th and 7th power of 6.5.
- The table was read by an AI from the text of the patent and traced before it was taken.

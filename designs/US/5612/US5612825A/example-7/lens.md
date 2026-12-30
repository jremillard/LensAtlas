# Zoom lens, 10 elements, 1 to 9.45 mm, f/1.6 to 3

- lens: US5612825A/example-7
- source: US5612825A
- example: Numerical example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.45
- f_number: 1.6 to 3
- half_field_deg: 26.2 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with 2
aspheric surfaces. The focal length is 1 to 9.45 mm at f/1.6 to 3, with a half field of 26.2 to 3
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
| 1 | 1 | 1.6 | 26.2 | 0.12 | 3.18 | 1.46 | 0.9783071 |
| 2 | 1.67 | not given | not given | 1.07 | 2.23 | 1.08 | 1.358232 |
| 3 | 9.45 | 3 | 3 | 3.08 | 0.22 | 1.46 | 0.9891472 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2974 | 0.1538 | 1.80518 / 25.4 |  |
| 2 | 3.5793 | 0.7538 | 1.51633 / 64.1 |  |
| 3 | -9.9405 | 0.0308 | air |  |
| 4 | 2.8066 | 0.3385 | 1.7432 / 49.3 |  |
| 5 | 5.0462 | d5 | air |  |
| 6 | 2.3885 | 0.0769 | 1.883 / 40.8 |  |
| 7 | 0.9753 | 0.5615 | air |  |
| 8 | -1.2635 | 0.0769 | 1.60311 / 60.7 | asphere |
| 9 | 1.4569 | 0.3231 | 1.84666 / 23.9 |  |
| 10 | 65.626 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 2.8885 | 0.5077 | 1.58313 / 59.4 | asphere |
| 13 | -5.4355 | d13 | air |  |
| 14 | 4.9507 | 0.1077 | 1.84666 / 23.8 |  |
| 15 | 1.7484 | 0.5385 | 1.48749 / 70.2 |  |
| 16 | -6.2998 | 0.0308 | air |  |
| 17 | 4.3446 | 0.3077 | 1.48749 / 70.2 |  |
| 18 | -4.6929 | 0.7692 | air |  |
| 19 | infinity | 0.7692 | 1.51633 / 64.1 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.0685483 | 2.57805E-03 | -2.89291E-03 | -8.5915E-02 |
| 12 | -0.128282 | -1.78597E-02 | 3.98701E-04 | -1.87841E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 7 in text.md |
| f_2 | focal length | position 2 | 1.67 | mm | 0.00668 | printed | lens table of numerical example 7 in text.md |
| f_3 | focal length | position 3 | 9.45 | mm | 0.05 | printed | lens table of numerical example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table is divided by the shortest focal length, but the printed aspheric terms are not:
  they belong to a lens 6.5 times larger. All thicknesses times 6.5 are round numbers, and only near
  this factor does the light come together at the short end (as printed the blur is 30 to 60 times
  larger). So A4, A6, A8 were multiplied by the 3rd, 5th and 7th power of 6.5.
- The table was read by an AI from the text of the patent and traced before it was taken.

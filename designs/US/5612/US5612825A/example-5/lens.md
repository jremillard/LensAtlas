# Zoom lens, 10 elements, 1 to 7.65 mm, f/1.47 to 2.48

- lens: US5612825A/example-5
- source: US5612825A
- example: Numerical example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.65
- f_number: 1.47 to 2.48
- half_field_deg: 26.6 to 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with 2
aspheric surfaces. The focal length is 1 to 7.65 mm at f/1.47 to 2.48, with a half field of 26.6 to
3.8 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.47 | 26.6 | 0.18 | 2.29 | 1.06 | 0.9322717 |
| 2 | 2.94 | not given | not given | 1.46 | 1 | 0.52 | 1.486017 |
| 3 | 7.65 | 2.48 | 3.8 | 2.22 | 0.25 | 1.15 | 0.8476463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.679 | 0.156 | 1.80518 / 25.4 |  |
| 2 | 2.978 | 0.782 | 1.60311 / 60.7 |  |
| 3 | -23.827 | 0.023 | air |  |
| 4 | 2.513 | 0.469 | 1.6485 / 53 |  |
| 5 | 7.028 | d5 | air |  |
| 6 | 3.338 | 0.078 | 1.883 / 40.8 |  |
| 7 | 0.867 | 0.504 | air |  |
| 8 | -1.068 | 0.078 | 1.65844 / 50.9 | asphere |
| 9 | 1.438 | 0.297 | 1.84666 / 23.8 |  |
| 10 | -6.072 | d10 | air |  |
| 11 | infinity | 0.2191 | air | stop |
| 12 | 2.765 | 0.579 | 1.58913 / 61.2 | asphere |
| 13 | -4.644 | d13 | air |  |
| 14 | 7.115 | 0.093 | 1.84666 / 23.8 |  |
| 15 | 1.908 | 0.657 | 1.48749 / 70.2 |  |
| 16 | -3.431 | 0.023 | air |  |
| 17 | 3.301 | 0.359 | 1.48749 / 70.2 |  |
| 18 | -6.719 | 0.782 | air |  |
| 19 | infinity | 0.79 | 1.51633 / 64.1 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.312812 | -1.57777E-02 | 7.30546E-03 | -2.92454E-01 |
| 12 | -0.0566843 | -2.87006E-02 | 5.28101E-03 | -1.68777E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 5 in text.md |
| f_2 | focal length | position 2 | 2.94 | mm | 0.0118 | printed | lens table of numerical example 5 in text.md |
| f_3 | focal length | position 3 | 7.65 | mm | 0.0306 | printed | lens table of numerical example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table is divided by the shortest focal length, but the printed aspheric terms are not:
  they belong to a lens 6.4 times larger. All thicknesses times 6.4 are round numbers, and only near
  this factor does the light come together at the short end (as printed the blur is 30 to 60 times
  larger). So A4, A6, A8 were multiplied by the 3rd, 5th and 7th power of 6.4.
- The Abbe number of the glass 1.88300 is printed as 4.08; 40.8 is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.

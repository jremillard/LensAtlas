# Zoom lens, 10 elements, 1 to 7.6 mm, f/1.65 to 2.6

- lens: US5612825A/example-6
- source: US5612825A
- example: Numerical example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.65 to 2.6
- half_field_deg: 24.5 to 3.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with 2
aspheric surfaces. The focal length is 1 to 7.6 mm at f/1.65 to 2.6, with a half field of 24.5 to
3.45 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.65 | 24.5 | 0.11 | 2.01 | 1.1 | 0.9464617 |
| 2 | 2.99 | not given | not given | 1.23 | 0.89 | 0.4 | 1.646473 |
| 3 | 7.6 | 2.6 | 3.45 | 1.89 | 0.23 | 1.1 | 0.9695237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.426 | 0.142 | 1.80518 / 25.4 |  |
| 2 | 2.61 | 0.657 | 1.60311 / 60.7 |  |
| 3 | -29.433 | 0.021 | air |  |
| 4 | 2.307 | 0.485 | 1.63854 / 55.4 |  |
| 5 | 7.08 | d5 | air |  |
| 6 | 3.366 | 0.071 | 1.883 / 40.8 |  |
| 7 | 0.786 | 0.387 | air |  |
| 8 | -0.932 | 0.071 | 1.63854 / 55.4 | asphere |
| 9 | 1.293 | 0.271 | 1.84666 / 23.8 |  |
| 10 | -7.541 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 2.096 | 0.614 | 1.51633 / 64.1 | asphere |
| 13 | -3.235 | d13 | air |  |
| 14 | 4.27 | 0.085 | 1.84666 / 23.8 |  |
| 15 | 1.546 | 0.5 | 1.48749 / 70.2 |  |
| 16 | -3.407 | 0.021 | air |  |
| 17 | 4.588 | 0.257 | 1.48749 / 70.2 |  |
| 18 | -9.046 | 0.714 | air |  |
| 19 | infinity | 0.721 | 1.51633 / 64.1 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -0.376999 | -4.50493E-02 | 1.24163E-01 | -1.11932E+00 |
| 12 | -0.784385 | -4.21002E-02 | 1.17879E-02 | -4.43213E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 6 in text.md |
| f_2 | focal length | position 2 | 2.99 | mm | 0.012 | printed | lens table of numerical example 6 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | lens table of numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table is divided by the shortest focal length, but the printed aspheric terms are not:
  they belong to a lens 7 times larger. All thicknesses times 7 are round numbers, and only near
  this factor does the light come together at the short end (as printed the blur is 30 to 60 times
  larger). So A4, A6, A8 were multiplied by the 3rd, 5th and 7th power of 7.
- Field: the full angles are printed in the wrong order, 6.9° to 49°.
- The table was read by an AI from the text of the patent and traced before it was taken.

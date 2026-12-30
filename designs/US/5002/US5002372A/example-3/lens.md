# Camera lens, 5 elements, 34.8 mm, f/3.6

- lens: US5002372A/example-3
- source: US5002372A
- example: Example 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.8
- f_number: 3.6
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system for amphibious camera and a
moving device using the same". It has 5 elements and 1 aspheric surface. The focal length is 34.8 mm
at f/3.6, with a half field of 31.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3000 | 4 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | 2 | air |  |
| 3 | 9.887 | 3 | 1.7725 / 49.6 | element 2 |
| 4 | 30.028 | 0.93 | air |  |
| 5 | -55.7 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 15.241 | 1.89 | air |  |
| 7 | 24.134 | 1.9 | 1.60342 / 38 | element 4 |
| 8 | -24.134 | 7.51 | air |  |
| 9 | -5.781 | 1.6 | 1.49171 / 57.4 | element 5, asphere |
| 10 | -7.75 | 15.8999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | -4.88E-03 | -4.46E-04 | 1.54E-04 | 4.94E-06 | -1.44E-05 | 8.56E-07 | 4.54E-07 | 5.89E-08 | 1.53E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.8 | mm | 0.139 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the lens of an underwater camera. The flat or weak glass in front (surfaces 1 and 2)
  touches the water when the camera is used there; here the lens is calculated in air. Examples 1,
  2, 3 and 7 use the same lens behind different front glasses.
- The odd coefficients b1 to b4 of the patent belong to the powers 3, 5, 7 and 9, the coefficients
  a1 to a5 to the powers 2 to 10.
- The coefficient a1 belongs to the second power, so it changes the focal length. The printed focal
  length follows only with it.
- Misprint corrected: b1 is printed as -4.46 x 10^-9 and taken as -4.46 x 10^-4, as in examples 1, 2
  and 7, which have the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

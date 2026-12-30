# Telephoto wide-angle lens, 6 elements, 100 mm, f/2.8

- lens: US4458991A/example-2
- source: US4458991A
- example: EXAMPLE 2 in text.md
- type: telephoto wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto wide-angle lens by Canon Kabushiki Kaisha from the patent "Photographic objective of
reduced size". It has 6 elements and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.33 | 5.64 | 1.6516 / 58.6 | element 1 |
| 2 | 46.6 | 0.29 | air |  |
| 3 | 28.27 | 5.82 | 1.51633 / 64.1 | element 2 |
| 4 | 92.14 | 2.29 | air |  |
| 5 | -175.65 | 2.2 | 1.84666 / 23.9 | element 3 |
| 6 | 41.88 | 3.36 | air |  |
| 7 | 65.81 | 7.96 | 1.63636 / 35.4 | element 4 |
| 8 | -29.57 | 1.45 | 1.816 / 46.6 | element 5 |
| 9 | -53.41 | 22.93 | air |  |
| 10 | -16.58 | 4.19 | 1.49171 / 57.4 | element 6, asphere |
| 11 | -24.02 | 34.37782 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | -5.8796E-03 | -1.1655E-04 | 1.4912E-05 | 6.2093E-07 | -2.1016E-07 | -2.1913E-09 | 1.5212E-09 | -6.9879E-11 | 7.0012E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms a1 to a5 are those of the powers 2, 4, 6, 8 and 10, b1 to b4 those of the
  powers 3, 5, 7 and 9; the formula is an image in the text. The printed focal length 100 comes out
  only with the term of the power 2 in place.
- The text allows the diaphragm between the third and the fourth or between the fourth and the last
  component.
- The table was read by an AI from the text of the patent and traced before it was taken.

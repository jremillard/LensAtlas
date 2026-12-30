# Telephoto wide-angle lens, 5 elements, 100 mm, f/2.8

- lens: US4458991A/example-3
- source: US4458991A
- example: EXAMPLE 3 in text.md
- type: telephoto wide-angle lens
- elements: 5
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
reduced size". It has 5 elements and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.68 | 5.4 | 1.6968 / 55.5 | element 1 |
| 2 | 64.82 | 0.35 | air |  |
| 3 | 31.52 | 6.5 | 1.56384 / 60.7 | element 2 |
| 4 | 111.28 | 2.15 | air |  |
| 5 | -170.28 | 2.74 | 1.84666 / 23.9 | element 3 |
| 6 | 59.88 | 5.61 | air |  |
| 7 | 84.89 | 7.96 | 1.63636 / 35.4 | element 4 |
| 8 | -81.1 | 28.98 | air |  |
| 9 | -18.2 | 5.02 | 1.49171 / 57.4 | element 5, asphere |
| 10 | -25.39 | 30.99628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | -5.0414E-03 | -9.4866E-05 | 8.6028E-06 | 5.5673E-07 | -1.2427E-07 | 2.3637E-10 | 5.3662E-10 | -2.2204E-11 | 1.4175E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms a1 to a5 are those of the powers 2, 4, 6, 8 and 10, b1 to b4 those of the
  powers 3, 5, 7 and 9; the formula is an image in the text. The printed focal length 100 comes out
  only with the term of the power 2 in place.
- The text allows the diaphragm between the third and the fourth or between the fourth and the last
  component.
- The table was read by an AI from the text of the patent and traced before it was taken.

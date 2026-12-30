# Projection lens, 7 elements, 94.8 mm, f/3.6

- lens: US5331462A/example-2
- source: US5331462A
- example: Example 2 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 94.8
- f_number: 3.6
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a long back focal
length". It has 7 elements and 1 aspheric surface. The focal length is 94.8 mm at f/3.6, with a half
field of 30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 362.72 | 4 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 2049.02 | 0.5 | air |  |
| 3 | 92.64 | 7.58 | 1.69895 / 30.1 | element 2 |
| 4 | -886.1 | 3.5 | 1.7725 / 49.6 | element 3 |
| 5 | 34.62 | 51.38 | air |  |
| 6 | 99.46 | 6.55 | 1.5927 / 35.3 | element 4 |
| 7 | 579.22 | 34.85 | air |  |
| 8 | -143.31 | 4 | 1.84666 / 23.9 | element 5 |
| 9 | 274.38 | 1.74 | air |  |
| 10 | -569.61 | 6.7 | 1.60311 / 60.7 | element 6 |
| 11 | -67.48 | 0.2 | air |  |
| 12 | 510.54 | 7.07 | 1.6968 / 55.5 | element 7 |
| 13 | -101.42 | 183.0583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.615E-07 | -3.555E-11 | -7.66E-14 | 4.15E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94.8 | mm | 0.379 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 12 is 510.54, the patent
  text has -510.54. The same surface is positive in the other two examples.
- The text prints the glass of the third lens (1.7725 / 49.6) one line too low, beside surface 5. It
  belongs behind surface 4, because the 51.38 behind surface 5 is the long air space that the other
  examples have too. With both changes the calculated focal length is 94.93; in the other two
  examples it is also about 0.1 to 0.2 % above the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.

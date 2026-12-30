# Camera lens, 13 elements, 13 mm, f/4

- lens: US3999840A/example-3
- source: US3999840A
- example: Example 3 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13
- f_number: 4
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Wide angle objective having a non-spherical
surface". It has 13 elements and 1 aspheric surface. The focal length is 13 mm at f/4, with a half
field of 59.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.25 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.341 | 4 | 1.64 / 60.2 | element 1, asphere |
| 2 | 32.584 | 13.145 | air |  |
| 3 | 41.808 | 3 | 1.64 / 60.2 | element 2 |
| 4 | 31.301 | 10.825 | air |  |
| 5 | 76.838 | 5 | 1.80518 / 25.4 | element 3 |
| 6 | 154.018 | 0.2 | air |  |
| 7 | 101.77 | 2.5 | 1.7725 / 49.6 | element 4 |
| 8 | 20.599 | 5.525 | air |  |
| 9 | 25.164 | 9.624 | 1.7552 / 27.5 | element 5 |
| 10 | 152.475 | 1.5 | air |  |
| 11 | infinity | 1.8 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 0.5 | air |  |
| 13 | 14.142 | 1 | 1.883 / 41 | element 7 |
| 14 | 7.486 | 3 | air |  |
| 15 | 26.776 | 5.891 | 1.7552 / 27.5 | element 8 |
| 16 | 43.727 | 7 | 1.51633 / 64.1 | element 9 |
| 17 | -10.62 | 2.5 | air |  |
| 18 | -25.398 | 4.788 | 1.7552 / 27.5 | element 10 |
| 19 | -915.785 | 1 | air |  |
| 20 | -24.503 | 1 | 1.883 / 41 | element 11 |
| 21 | 36.421 | 5 | 1.48749 / 70.1 | element 12 |
| 22 | -13.504 | 0.1 | air |  |
| 23 | 62 | 4.5 | 1.7725 / 49.6 | element 13 |
| 24 | -37.307 | 36.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.3192E-06 | 1.95593E-10 | -3.74324E-13 | 1.44546E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.052 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 36.5 | mm | 0.05 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter T is a flat glass plate in front of the diaphragm.
- The printed table of the shape of surface 1 (up to 44 mm from the axis) agrees with these
  coefficients to five decimals.
- Stop: the text says that the diaphragm is between the fifth and the sixth member.
- The table was read by an AI from the text of the patent and traced before it was taken.

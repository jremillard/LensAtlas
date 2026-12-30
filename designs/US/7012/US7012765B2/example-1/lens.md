# Camera lens, 4 elements, 4.65 mm, f/4.12

- lens: US7012765B2/example-1
- source: US7012765B2
- example: Example 1, table 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 4.12
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.65 mm at f/4.12, with a
half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.236 | 1.28 | 1.53175 / 56.5 | element 1, asphere |
| 2 | -1.651 | 0.58 | air | asphere |
| 3 | -1.094 | 0.65 | 1.583 / 30 | element 2, asphere |
| 4 | -7.018 | 0.17 | air | asphere |
| 5 | -3.852 | 1.07 | 1.53175 / 56.5 | element 3, asphere |
| 6 | -1.674 | 0.15 | air | asphere |
| 7 | 1.981 | 0.74 | 1.53175 / 56.5 | element 4, asphere |
| 8 | 1.681 | 1.29 | air | asphere |
| 9 | infinity | 0.47 | 1.5488 / 67 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 12 | infinity | 0.4924461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 83.9056 | -7.95109E-02 | 9.0704E-03 | -1.36266E-01 | 0 | 0 |
| 2 | 0.262549 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.696564 | 5.36294E-02 | 2.15506E-02 | -1.90238E-03 | 0 | 0 |
| 4 | -52.5529 | 0 | 0 | 0 | 0 | 0 |
| 5 | -44.3794 | 0 | 0 | 0 | 0 | 0 |
| 6 | -4.37267 | -4.58027E-02 | 2.19871E-02 | -3.90408E-03 | 3.67144E-04 | -1.40145E-05 |
| 7 | -2.71095 | -5.0228E-02 | 1.03605E-02 | -1.55149E-03 | 5.49648E-05 | -7.61123E-06 |
| 8 | -5.60134 | -3.64013E-02 | 5.19954E-03 | -5.12102E-04 | -3.55924E-05 | 4.52479E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

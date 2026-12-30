# Camera lens, 4 elements, 4.62 mm, f/4

- lens: US7012765B2/example-3
- source: US7012765B2
- example: Example 3, table 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 4
- half_field_deg: 31.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 6 aspheric surfaces. The focal length is 4.62 mm at f/4, with a half
field of 31.35 degrees.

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
- Half field: 31.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.249 | 1.4 | 1.525 / 56.5 | element 1, asphere |
| 2 | -1.533 | 0.56 | air | asphere |
| 3 | -1.071 | 0.7 | 1.583 / 30 | element 2, asphere |
| 4 | -8.63 | 0.18 | air |  |
| 5 | -8.63 | 1.4 | 1.525 / 56.5 | element 3 |
| 6 | -1.475 | 0.15 | air | asphere |
| 7 | 2.999 | 0.75 | 1.583 / 30 | element 4, asphere |
| 8 | 1.747 | 1.03 | air | asphere |
| 9 | infinity | 0.47 | 1.5488 / 67 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 12 | infinity | 0.6954323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 77.4968 | -5.43603E-02 | -1.03748E-02 | -3.95053E-02 | 0 | 0 |
| 2 | 0.151227 | 1.14048E-02 | 9.90814E-05 | 1.32594E-03 | 0 | 0 |
| 3 | -0.602209 | 5.67399E-02 | 6.07239E-03 | 5.95071E-03 | 0 | 0 |
| 6 | -3.28843 | -4.94607E-02 | 1.89462E-02 | -4.61869E-03 | 7.3429E-04 | -5.24586E-05 |
| 7 | -4.50902 | -2.96054E-02 | 4.99689E-03 | -1.04125E-03 | 1.25386E-04 | -1.19113E-05 |
| 8 | -5.75256 | -2.27327E-02 | 2.33017E-03 | -1.35574E-04 | -1.68679E-05 | 1.56179E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

# Compact camera lens of telephoto type, 4 elements, 100 mm, f/3.5

- lens: US4373786A/example
- source: US4373786A
- example: Example
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for small cameras with a wide field of 63 degrees. The first three lenses collect the
light, and a thick plastic meniscus near the film, with one aspheric face, stretches the focal
length, so that the lens is shorter than its focal length. All lengths are for a focal length of 100
mm and can be scaled. From the patent "Photographic objective of reduced size".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. The middle of the space behind the third lens is used here: 10.255
  behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.32 | 8.59 | 1.7725 / 49.6 |  |
| 2 | 86 | 2.66 | air |  |
| 3 | -159.52 | 2.86 | 1.80518 / 25.4 |  |
| 4 | 43.65 | 5.33 | air |  |
| 5 | 69.12 | 5.44 | 1.60342 / 38 |  |
| 6 | -69.12 | 20.51 | air |  |
| 7 | -16.56 | 4.58 | 1.49171 / 57.4 | asphere |
| 8 | -22.2 | 47.022 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -1.7023E-03 | -5.4318E-05 | 6.5538E-06 | 7.3458E-08 | -7.4579E-08 | 1.5509E-09 | 2.874E-10 | -1.3024E-11 | 1.1786E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7: the patent writes it as a sphere of radius R* = R / (1 - 2 R A1) plus terms A1 y², A2
  y⁴ and so on, and B1 y³, B2 y⁵ and so on. The equation itself is a picture in the text. With the
  radius R = -16.56 and the term A1 y² added to it, the focal length is 100.06 mm (printed 100), so
  this is the meaning. Without A1 it is 93.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens, 6 elements, 42.9 mm, f/8

- lens: US5134522A/example-3
- source: US5134522A
- example: Example 3 (Table 3) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.9
- f_number: 8
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Co., Ltd. from the patent "Projection lens system". It has 6
elements and 1 aspheric surface. The focal length is 42.9 mm at f/8, with a half field of 14.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.37 | 2.2 | 1.4875 / 70.4 | element 1 |
| 2 | -21.59 | 1 | 1.8075 / 35.4 | element 2 |
| 3 | 28.29 | 0.5 | air |  |
| 4 | infinity | 5 | air | stop |
| 5 | 87.58 | 1.5 | 1.6734 / 29.3 | element 3 |
| 6 | -23.35 | 1.5 | air |  |
| 7 | -5.03 | 0.7 | 1.6405 / 60.1 | element 4 |
| 8 | -9.74 | 7.1 | air |  |
| 9 | -11.58 | 2 | 1.6968 / 56.5 | element 5, asphere |
| 10 | -17.53 | 12.5 | air |  |
| 11 | infinity | 3 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | -2.687684 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 4.9687E-05 | 4.5787E-06 | -1.9724E-07 | 4.8213E-09 | -4.4311E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.9 | mm | 0.55 | printed | Example 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the diaphragm S stands between the first and the second lens group, close to
  the first. The table counts two spaces there; the plane between them is surface 4 here.
- The last plate, 3 thick, stands before the film. The image of a distant object lies 2.6 to 2.7 mm
  in front of its rear face; for a screen at 1 m it lies 0.6 to 0.8 mm in front of it.
- The calculated focal length is 42.40. The distances are printed with one decimal only; 0.05 mm in
  one of the first ones changes the focal length by 0.15 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 3 elements, 5.41 mm, f/2.8

- lens: US5940219A/example-1
- source: US5940219A
- example: TABLES 1 and 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 2.8
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 3 elements and
4 aspheric surfaces. The focal length is 5.41 mm at f/2.8, with a half field of 21.5 degrees.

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
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1303 | 1 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 2.134 | 0.52 | air | asphere |
| 3 | -2.2118 | 1 | 1.49018 / 57.8 | element 2, asphere |
| 4 | -2.2079 | 0.2 | air | asphere |
| 5 | 3.7211 | 3.35 | 1.7433 / 49.2 | element 3 |
| 6 | 5.9005 | 2.455592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.796741E-03 | -1.628679E-06 | -2.884838E-09 | -1.783263E-11 |
| 2 | 0 | 4.58525E-04 | 3.061548E-08 | -2.75653E-09 | -1.7826E-11 |
| 3 | 0 | -1.139527E-03 | -1.040482E-06 | -2.819457E-09 | -1.782867E-11 |
| 4 | 0 | 7.39666E-03 | 7.396606E-07 | -2.722668E-09 | -1.782451E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.036 | printed | TABLES 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected after a second look at the text: surfaces 1 and 2 had the aspheric terms of example 2
  (Table 4). The terms of Table 2 belong to this example, and the light is sharper with them.
- The conic factor K is printed as 1.00000, which means a sphere here (1 + the usual conic
  constant).
- The table was read by an AI from the text of the patent and traced before it was taken.

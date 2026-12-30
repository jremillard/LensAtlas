# Camera lens, 2 elements, 36.02 mm, f/8

- lens: US5978159A/example-4
- source: US5978159A
- example: Example 4, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.02
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Hybrid photographic objective". It has 2
elements and one aspheric surface. The focal length is 36.02 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.71078 | 3 | 1.51633 / 64.15 | element 1 |
| 2 | 30.64933 | 3 | air |  |
| 3 | infinity | 5 | air | stop |
| 4 | -20.19943 | 2.5 | 1.49241 / 57.66 | element 2 |
| 5 | -11.2478 | 0 | air |  |
| 6 | -11.84746 | 31.787584 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.044E-08 | -6.2362E-09 | 2.9135E-10 | -4.7735E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.02 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 31.87 | mm | 0.127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as -11.8478 and taken as -11.2478. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

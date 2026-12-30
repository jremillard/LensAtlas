# Zoom lens, 10 elements, 4.509 to 44.798 mm, f/1.653 to 2.215

- lens: US5583698A/table-19
- source: US5583698A
- example: Table 19 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.509 to 44.798
- f_number: 1.653 to 2.215
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Aspherical zoom lens". It
has 10 elements and 4 aspheric surfaces. The focal length is 4.509 to 44.798 mm at f/1.653 to 2.215.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d10 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.509 | 2000 | 1.653 | 0.7 | 16.743 | 5.145 | 1.01 | 2.061327 |
| 2 | 23.114 | 2000 | 1.979 | 11.75 | 5.693 | 1.834 | 4.312 | 2.059411 |
| 3 | 44.798 | 2000 | 2.215 | 14.791 | 2.652 | 4.207 | 1.949 | 2.061429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.44 | 0.9 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 16.601 | 5.4 | 1.58913 / 61.2 | element 2 |
| 3 | -109.514 | 0.2 | air |  |
| 4 | 15.771 | 2.3 | 1.60311 / 60.7 | element 3 |
| 5 | 25.77 | d5 | air |  |
| 6 | 21.035 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 5.242 | 2.8 | air |  |
| 8 | -6.759 | 0.8 | 1.66547 / 55.2 | element 5 |
| 9 | 7.356 | 2.05 | 1.84666 / 23.9 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 19.122 | 1.98 | 1.5145 / 63.1 | element 7, asphere |
| 12 | -39.494 | d12 | air | asphere |
| 13 | -17.936 | 0.6 | 1.84666 / 23.9 | element 8 |
| 14 | 74.639 | 2.21 | 1.5145 / 63.1 | element 9 |
| 15 | -11.866 | 0.1 | air | asphere |
| 16 | 21.274 | 3.62 | 1.48749 / 70.2 | element 10 |
| 17 | -10.288 | d17 | air |  |
| 18 | infinity | 14 | 1.58913 / 61 | plate |
| 19 | infinity | 3.9 | 1.51633 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.02513E-08 | -2.72954E-09 | 4.14093E-11 | -1.97844E-13 |
| 11 | -2.50876 | -1.11214E-04 | -8.60063E-06 | 1.47214E-08 | -1.35784E-09 |
| 12 | 0 | -7.09184E-06 | -1.08469E-05 | 8.22637E-08 | -2.21015E-09 |
| 15 | -3.03824 | 2.1998E-05 | 4.84147E-06 | 4.88427E-08 | -5.87663E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.509 | mm | 0.018 | printed | Table 19 in text.md |
| f_2 | focal length | position 2 | 23.114 | mm | 0.0925 | printed | Table 19 in text.md |
| f_3 | focal length | position 3 | 44.798 | mm | 0.179 | printed | Table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 11 is printed as 2.50876. Used here: -2.50876, as in the sets of
  tables 31 and 35. With it the light on the axis is sharp at all three positions; with the plus
  sign the blur is 25 times as large. The surface numbers 11 to 20 are printed as 1 to 10.
- The zoom distances are those for an object at 2 m.
- The table was read by an AI from the text of the patent and traced before it was taken.

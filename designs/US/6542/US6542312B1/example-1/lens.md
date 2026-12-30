# Zoom lens, 10 elements, 3.745 to 52.537 mm, f/1.871 to 3.082

- lens: US6542312B1/example-1
- source: US6542312B1
- example: Example 1, tables 1 to 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.745 to 52.537
- f_number: 1.871 to 3.082
- half_field_deg: 29.842 to 2.214
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
using the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.745 to 52.537 mm
at f/1.871 to 3.082, with a half field of 29.842 to 2.214 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.745 | 2000 | 1.871 | 29.842 | 0.6 | 14.98 | 7.491 | 1.009 | 2.70759 |
| 2 | 24.685 | 2000 | 2.453 | 4.592 | 11.258 | 4.322 | 1.851 | 6.649 | 2.707635 |
| 3 | 52.537 | 2000 | 3.082 | 2.214 | 13.722 | 1.858 | 5.912 | 2.588 | 2.707751 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.088 | 0.7 | 1.80518 / 25.5 | element 1 |
| 2 | 15.861 | 4.2 | 1.60311 / 60.7 | element 2 |
| 3 | -169.488 | 0.15 | air |  |
| 4 | 14.758 | 2.45 | 1.6968 / 55.6 | element 3 |
| 5 | 46.48 | d5 | air |  |
| 6 | 48.342 | 0.5 | 1.806 / 40.7 | element 4 |
| 7 | 3.931 | 2.02 | air |  |
| 8 | -6.559 | 0.55 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 4.179 | 1.9 | 1.80518 / 25.5 | element 6 |
| 10 | -450 | d10 | air |  |
| 11 | 7.869 | 3.25 | 1.5145 / 63.1 | element 7, asphere |
| 12 | -14.227 | 0.1 | air | asphere |
| 13 | 6.937 | 2.2 | 1.51895 / 57.3 | element 8 |
| 14 | -29.395 | 0.5 | air |  |
| 15 | -50.017 | 0.5 | 1.80518 / 25.5 | element 9 |
| 16 | 5.348 | d16 | air |  |
| 17 | 7.419 | 2 | 1.5145 / 63.1 | element 10, asphere |
| 18 | -25.603 | d18 | air |  |
| 19 | infinity | 2.6 | 1.51633 / 64.1 | filters and cover as one block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 2.16598 | 9.19843E-04 | -2.43342E-05 | 0 |
| 11 | -1.01609 | -1.26963E-04 | 4.28625E-06 | 8.53637E-08 |
| 12 | -1.99259 | 1.39183E-04 | 4.35055E-06 | 1.00886E-07 |
| 17 | -1.69352 | 1.39165E-04 | 1.11323E-05 | -9.40633E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.745 | mm | 0.015 | printed | Example 1, tables 1 to 3, in text.md |
| f_2 | focal length | position 2 | 24.685 | mm | 0.0987 | printed | Example 1, tables 1 to 3, in text.md |
| f_3 | focal length | position 3 | 52.537 | mm | 0.21 | printed | Example 1, tables 1 to 3, in text.md |
| f_group3 | focal length of group 3 | surfaces 11 to 16 | 11.24 | mm | 0.02 | printed | below the tables of example 1 in text.md |
| f_group4 | focal length of group 4 | surfaces 17 to 18 | 11.415 | mm | 0.02 | printed | below the tables of example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for an object 2 m in front of the lens; the printed focal lengths are those for a
  far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

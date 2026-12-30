# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-5
- source: US5666228A
- example: Table 5 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.99997
- f_number: 2.53
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements and 4 aspheric surfaces. The focal length is 0.99997 mm at f/2.53, with a half field of
41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6333 | 0.1776 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.7461 | 0.5408 | air | asphere |
| 3 | 3.0271 | 0.1421 | 1.6584 / 50.9 | element 2 |
| 4 | 0.8925 | 0.8193 | air |  |
| 5 | 4.6854 | 0.5037 | 1.8467 / 23.9 | element 3 |
| 6 | -1.4188 | 0.1527 | 1.7234 / 38 | element 4 |
| 7 | 13.5067 | 0.9458 | air |  |
| 8 | -5.2799 | 0.2172 | 1.491 / 57.6 | element 5, asphere |
| 9 | -1.4198 | 0.0511 | air | asphere |
| 10 | -2.8135 | 0.1119 | 1.8467 / 23.9 | element 6 |
| 11 | 2.5544 | 0.7217 | 1.4875 / 70.2 | element 7 |
| 12 | -1.5086 | 0.0102 | air |  |
| 13 | 8.0709 | 0.6548 | 1.6204 / 60.3 | element 8 |
| 14 | -2.0473 | 0.3 | air |  |
| 15 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 16 | infinity | 0.7391731 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.874E-02 | -8.802E-03 | 2.835E-03 | 1.097E-04 |
| 2 | 0 | 5.069E-02 | 1.106E-02 | -5.143E-03 | -4.986E-03 |
| 8 | 0 | -6.231E-02 | 1.033E-03 | -1.516E-04 | -1.173E-03 |
| 9 | 0 | 8.155E-02 | 2.384E-03 | -9.927E-04 | -1.218E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 8 and 9) |  | -1.82 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 7) divided by that of the second group (surfaces 8 to 14) |  | -1.65 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -1.82, first to second
  group -1.65. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The table was read by an AI from the text of the patent and traced before it was taken.

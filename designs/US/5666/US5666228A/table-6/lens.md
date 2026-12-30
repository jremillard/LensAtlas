# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-6
- source: US5666228A
- example: Table 6 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.53
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.53, with a half field of 41.6
degrees.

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
| 1 | 3.1676 | 0.1776 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.6155 | 0.5773 | air | asphere |
| 3 | 3.0673 | 0.1421 | 1.6584 / 50.9 | element 2 |
| 4 | 0.8942 | 0.8885 | air |  |
| 5 | 4.8498 | 0.4934 | 1.8467 / 23.9 | element 3 |
| 6 | -1.5527 | 0.0101 | air |  |
| 7 | -1.5618 | 0.1522 | 1.7234 / 38 | element 4 |
| 8 | 25.0867 | 0.8923 | air |  |
| 9 | -4.7638 | 0.211 | 1.491 / 57.6 | element 5, asphere |
| 10 | -1.4327 | 0.0507 | air | asphere |
| 11 | -2.7807 | 0.1116 | 1.8467 / 23.9 | element 6 |
| 12 | 2.436 | 0.7034 | 1.4875 / 70.2 | element 7 |
| 13 | -1.5183 | 0.0102 | air |  |
| 14 | 7.7722 | 0.6479 | 1.6204 / 60.3 | element 8 |
| 15 | -2.0092 | 0.3 | air |  |
| 16 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 17 | infinity | 0.7408004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.756E-02 | -8.16E-03 | 3.012E-03 | 9.021E-05 |
| 2 | 0 | 5.268E-02 | 1.11E-02 | -5.16E-03 | -5.014E-03 |
| 9 | 0 | -6.232E-02 | 9.885E-04 | -1.591E-04 | -1.204E-03 |
| 10 | 0 | 8.144E-02 | 2.464E-03 | -1E-03 | -1.25E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 9 and 10) |  | -1.71 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 8) divided by that of the second group (surfaces 9 to 15) |  | -1.82 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -1.71, first to second
  group -1.82. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The table was read by an AI from the text of the patent and traced before it was taken.

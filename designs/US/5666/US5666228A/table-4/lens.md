# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-4
- source: US5666228A
- example: Table 4 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.53
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.53, with a half field of 41.7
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
- Half field: 41.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3128 | 0.1782 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.6169 | 0.5663 | air | asphere |
| 3 | 2.9762 | 0.1425 | 1.6667 / 48.3 | element 2 |
| 4 | 0.8986 | 0.4376 | air |  |
| 5 | -23.0277 | 0.1532 | 1.7205 / 34.7 | element 3 |
| 6 | 1.5596 | 0.5539 | 1.8467 / 23.9 | element 4 |
| 7 | -7.2509 | 1.5328 | air |  |
| 8 | 23.3717 | 0.3054 | 1.491 / 57.6 | element 5, asphere |
| 9 | -1.8527 | 0.0509 | air | asphere |
| 10 | -5.7049 | 0.112 | 1.8467 / 23.9 | element 6 |
| 11 | 3.1907 | 0.0171 | air |  |
| 12 | 3.4089 | 0.6701 | 1.4875 / 70.2 | element 7 |
| 13 | -1.9736 | 0.0102 | air |  |
| 14 | 5.6526 | 0.5333 | 1.6204 / 60.3 | element 8 |
| 15 | -3.0301 | 0.3 | air |  |
| 16 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 17 | infinity | 0.712058 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.863E-02 | -1.059E-02 | 3.352E-03 | 5.455E-04 |
| 2 | 0 | 4.625E-02 | 1.116E-02 | -5.199E-03 | -5.03E-03 |
| 8 | 0 | -2.043E-02 | 3.476E-03 | 5.165E-04 | -7.465E-05 |
| 9 | 0 | 3.654E-02 | -2.504E-03 | -6.037E-04 | -2.028E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 8 and 9) |  | -1.9 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 7) divided by that of the second group (surfaces 8 to 15) |  | -1.24 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -1.9, first to second group
  -1.24. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The table was read by an AI from the text of the patent and traced before it was taken.

# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-1
- source: US5666228A
- example: Table 1 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.53
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.53, with a half field of 41.5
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
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6403 | 0.177 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.7102 | 0.5278 | air | asphere |
| 3 | 2.8106 | 0.1415 | 1.7015 / 41.2 | element 2 |
| 4 | 0.898 | 0.5897 | air |  |
| 5 | 13.3487 | 0.1522 | 1.7015 / 41.2 | element 3 |
| 6 | 1.0944 | 0.5629 | 1.8467 / 23.9 | element 4 |
| 7 | -14.6965 | 1.062 | air |  |
| 8 | -2.3025 | 0.1617 | 1.491 / 57.6 | element 5, asphere |
| 9 | -1.6797 | 0.0505 | air | asphere |
| 10 | -5.3445 | 0.1112 | 1.8467 / 23.9 | element 6 |
| 11 | 2.2489 | 0.6962 | 1.4875 / 70.2 | element 7 |
| 12 | -1.4544 | 0.0101 | air |  |
| 13 | 7.1353 | 0.6488 | 1.6204 / 60.3 | element 8 |
| 14 | -1.9649 | 0.3 | air |  |
| 15 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 16 | infinity | 0.7423264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.896E-02 | -9.712E-03 | 3.396E-03 | 2.617E-04 |
| 2 | 0 | 4.584E-02 | 1.162E-02 | -4.963E-03 | -4.959E-03 |
| 8 | 0 | -6.154E-02 | 1.518E-03 | -1.567E-04 | -1.165E-03 |
| 9 | 0 | 8.329E-02 | 1.555E-03 | -9.957E-04 | -1.199E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 8 and 9) |  | -0.58 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 7) divided by that of the second group (surfaces 8 to 14) |  | -1.74 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -0.58, first to second
  group -1.74. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The table was read by an AI from the text of the patent and traced before it was taken.

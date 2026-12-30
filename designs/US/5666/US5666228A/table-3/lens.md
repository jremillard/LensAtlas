# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-3
- source: US5666228A
- example: Table 3 in text.md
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
| 1 | 3.7353 | 0.1774 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.7522 | 0.5348 | air | asphere |
| 3 | 3.0247 | 0.1419 | 1.6667 / 48.3 | element 2 |
| 4 | 0.891 | 0.4173 | air |  |
| 5 | 31.0582 | 0.1527 | 1.7205 / 34.7 | element 3 |
| 6 | 1.1637 | 0.582 | 1.8467 / 23.9 | element 4 |
| 7 | -14.0661 | 1.257 | air |  |
| 8 | -15.7604 | 0.3041 | 1.491 / 57.6 | element 5, asphere |
| 9 | -1.4482 | 0.0507 | air | asphere |
| 10 | -2.6652 | 0.1115 | 1.8467 / 23.9 | element 6 |
| 11 | 5.0103 | 0.0258 | air |  |
| 12 | 5.9343 | 0.6814 | 1.4875 / 70.2 | element 7 |
| 13 | -1.4906 | 0.0101 | air |  |
| 14 | 10.2638 | 0.5688 | 1.6204 / 60.3 | element 8 |
| 15 | -2.2813 | 0.3 | air |  |
| 16 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 17 | infinity | 0.725157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.884E-02 | -9.246E-03 | 3.1E-03 | 1.899E-04 |
| 2 | 0 | 4.756E-02 | 1.118E-02 | -5.025E-03 | -4.93E-03 |
| 8 | 0 | -5.947E-02 | 6.514E-04 | -3.071E-04 | -1.18E-03 |
| 9 | 0 | 8.219E-02 | 2.566E-03 | -7.778E-04 | -1.166E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 8 and 9) |  | -2.15 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 7) divided by that of the second group (surfaces 8 to 15) |  | -1.34 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -2.15, first to second
  group -1.34. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The second pair of aspheric rows is printed for surfaces 9 and 10. Used here: 8 and 9, the two
  sides of the plastic lens, which the text names as aspheric. As printed the light at the edge of
  the pupil misses the focus by half the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 6 elements, 4.042 mm, f/2.2

- lens: US10613293B2/embodiment-1
- source: US10613293B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.042
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 4.042 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.998 | 0.423 | 1.5449 / 55.93 | element 1, asphere |
| 2 | 6.572 | 0.038 | air | asphere |
| 3 | 3.145 | 0.22 | 1.6397 / 23.53 | element 2, asphere |
| 4 | 2.841 | 0.321 | air | asphere |
| 5 | -4.331 | 0.21 | 1.9229 / 18.9 | element 3, asphere |
| 6 | -13.223 | 0.099 | air | asphere |
| 7 | 4.995 | 0.494 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -17.238 | 0.74 | air | asphere |
| 9 | 10.23 | 0.752 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -1.664 | 0.668 | air | asphere |
| 11 | -1.924 | 0.321 | 1.7292 / 54.68 | element 6, asphere |
| 12 | 4.762 | 0.192 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.27062 | 0.0037723 | 0.0075808 | -0.016652 | 0.015758 | 6.4716E-04 | -0.0091148 | 0.0091702 |
| 2 | -140 | -0.018567 | 0.0065283 | 0.019131 | 0.010169 | -9.9431E-04 | -0.0081469 | 0.0093784 |
| 3 | -19.222 | -0.038105 | -0.0089198 | 0.022719 | 0.02175 | 0.0016145 | -0.0089791 | -0.0028964 |
| 4 | -0.69016 | -0.053107 | -0.035921 | -0.0011986 | 0.011125 | -0.0070571 | -0.0055521 | 0.0099175 |
| 5 | 13.812 | 0.0042291 | -0.0037477 | -0.0061809 | -0.0011298 | -0.0058939 | 0.0036285 | 0.016346 |
| 6 | 111.31 | -0.045291 | 0.053247 | 0.012871 | -0.016622 | 0.006189 | -0.003332 | 0.0028133 |
| 7 | -46.339 | -0.10856 | 0.046033 | 0.0028021 | -0.0011802 | -3.3309E-04 | -5.5773E-04 | -2.1592E-04 |
| 8 | 107.57 | -0.072429 | 0.0010693 | -0.0052525 | 0.0047161 | 3.5295E-05 | -1.6649E-04 | 2.0649E-04 |
| 9 | -107.46 | -0.038507 | 0.01235 | -0.0031991 | -5.9279E-05 | 4.8764E-05 | 2.6196E-05 | -4.1017E-06 |
| 10 | -0.63568 | 0.029756 | 0.0057298 | -6.0164E-04 | 2.4199E-04 | -3.5921E-05 | -6.2482E-06 | 1.1037E-06 |
| 11 | -3.6431 | -0.02497 | 0.0055014 | 1.643E-04 | -6.303E-05 | -6.1439E-06 | 1.5318E-06 | -7.4867E-08 |
| 12 | 0.87981 | -0.038367 | 0.0041231 | -2.7175E-04 | 2.0036E-05 | -6.359E-06 | 8.1364E-07 | -3.3139E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.042 | mm | 0.0162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- The focal length 4.048 mm of the first reading belongs to another embodiment. The table of values
  prints 4.042 mm for embodiment 1; the lens table gives 4.045 mm.
- The aspheric terms are those of table 2 (earlier the terms of embodiment 2 stood here by mistake). In
  the text the exponent of A10 of surface 1 is lost ("1.5758E-R2"). It is taken as -02: with it the
  images are sharp, with -01 or -03 they are more than 20 times worse.

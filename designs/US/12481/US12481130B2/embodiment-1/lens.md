# Camera lens, 7 elements, 4.735 mm

- lens: US12481130B2/embodiment-1
- source: US12481130B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.735
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 14 aspheric surfaces. The focal length is 4.735 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 0.809 | 1.545 / 55.81 | element 1, asphere |
| 2 | 12.064 | 0.196 | air | asphere |
| 3 | 13.483 | 0.24 | 1.67 / 19.39 | element 2, asphere |
| 4 | 4.236 | 0.268 | air | asphere |
| 5 | 6.29 | 0.24 | 1.67 / 19.39 | element 3, asphere |
| 6 | 6.496 | 0.241 | air | asphere |
| 7 | 21.26 | 0.534 | 1.545 / 55.81 | element 4, asphere |
| 8 | 16.733 | 0.159 | air | asphere |
| 9 | 5.201 | 0.4 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 4.597 | 0.255 | air | asphere |
| 11 | 2.591 | 0.593 | 1.545 / 55.81 | element 6, asphere |
| 12 | -10.715 | 0.669 | air | asphere |
| 13 | -5.065 | 0.39 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 2.807 | 0.204 | air | asphere |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.481 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -7.7121E-04 | 0.00776 | -0.017288 | 0.020541 | -0.013409 |
| 2 | 0 | -0.019648 | 0.027868 | -0.035469 | 0.034202 | -0.022505 |
| 3 | 0 | -0.051873 | 0.082424 | -0.073583 | 0.05874 | -0.041364 |
| 4 | 0 | -0.055089 | 0.10575 | -0.12989 | 0.15191 | -0.14339 |
| 5 | 0 | -0.061896 | 0.01875 | -0.063262 | 0.11948 | -0.13685 |
| 6 | 0 | -0.042185 | 0.014744 | -0.050038 | 0.11409 | -0.16107 |
| 7 | 0 | -0.047329 | 0.11345 | -0.39517 | 0.82102 | -1.0775 |
| 8 | 0 | -0.13342 | 0.14866 | -0.17122 | 0.087126 | 0.0045407 |
| 9 | 0 | -0.2246 | 0.24253 | -0.19642 | 0.081349 | -0.017321 |
| 10 | 0 | -0.2543 | 0.17432 | -0.082011 | 0.01881 | -0.0052248 |
| 11 | -0.20475 | -0.065755 | -0.032238 | 0.045613 | -0.018104 | -0.0060735 |
| 12 | 0 | 0.10789 | -0.13227 | 0.09816 | -0.046443 | 0.013553 |
| 13 | 0 | -0.078966 | -0.042184 | 0.047281 | -0.016115 | 0.002947 |
| 14 | -0.44508 | -0.1097 | 0.020389 | 0.0010527 | -0.0018164 | 5.3084E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.735 | mm | 0.0189 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent. The text prints
  0..0000E, read as 0.0000E. The text prints 82424E-02, read as 8.2424E-02.

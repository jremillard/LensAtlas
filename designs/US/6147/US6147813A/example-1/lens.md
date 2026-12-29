# Camera lens, 3 elements, 24 to 45.12 mm, f/5.77 to 10.85

- lens: US6147813A/example-1
- source: US6147813A
- example: Example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 45.12
- f_number: 5.77 to 10.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 4
aspheric surfaces. The focal length is 24 to 45.12 mm at f/5.77 to 10.85. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 24 | 5.77 | not given | 18.1643 | 5.148377 |
| 2 | 34 | 8.17 | not given | 13.6239 | 15.866161 |
| 3 | 45.12 | 10.85 | not given | 10.9392 | 27.780609 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.0045 | 3.26454 | 1.747509 / 37.2611 | element 1, conic |
| 2 | 76.7339 | 1.32593 | air | conic |
| 3 | 23.8927 | 3 | 1.487 / 70.4 | element 2, conic |
| 4 | -6.99216 | d4 | air | conic |
| 5 | -11.8156 | 1 | 1.62 / 60.3 | element 3 |
| 6 | -280.601 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2 | -0.000163732 | 0.0000103219 | -0.000000170214 | -0.00000000196464 |
| 2 | 10.219621 | 0.000394513 | 0.0000530096 | -0.000000848237 | 0.000000146276 |
| 3 | -17.66172 | 0.000222429 | 0.0000408539 | 0.000000339004 | 0.000000135825 |
| 4 | -0.13992 | -0.0000594858 | 0.0000105096 | -0.00000048919 | 0.000000134211 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 45.12 | mm | 0.18 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the spaces d4 as 18.1643 to 10.9392 to 13.6239. The last two are in the wrong
  order: 34 mm follow from 13.6239 and 45.12 mm from 10.9392. They stand in the right order here.
- The patent prints the first term of the asphere as a Y², which is a misprint for a Y⁴.

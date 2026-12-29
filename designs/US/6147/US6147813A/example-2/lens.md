# Camera lens, 3 elements, 26.39 to 49.6 mm, f/6.35 to 11.93

- lens: US6147813A/example-2
- source: US6147813A
- example: Example 2, in text.md
- type: camera lens
- elements: 3
- surfaces: conic, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.39 to 49.6
- f_number: 6.35 to 11.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 6
aspheric surfaces. The focal length is 26.39 to 49.6 mm at f/6.35 to 11.93. The table gives 3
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
| 1 | 26.39 | 6.35 | not given | 19.9535 | 5.379005 |
| 2 | 34.19 | 8.22 | not given | 15.5227 | 14.32366 |
| 3 | 49.6 | 11.93 | not given | 10.8598 | 32.014048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.6495 | 1.10013 | 1.734826 / 36.9615 | element 1, conic |
| 2 | 1621.7 | 0.79621 | air | conic |
| 3 | 87.2737 | 2.922 | 1.492609 / 67.0644 | element 2, conic |
| 4 | -6.04327 | d4 | air | conic |
| 5 | -13.3418 | 1 | 1.55385 / 64.3311 | element 3, conic |
| 6 | -1907.72 | d6 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.794321 | -3.46085E-04 | 5.6779E-05 | -6.50261E-07 | -8.76053E-08 |
| 2 | -29.88028 | 1.42357E-04 | 9.80052E-05 | 2.91605E-06 | 3.35776E-08 |
| 3 | -20 | -6.73834E-04 | -7.00292E-06 | 8.82496E-06 | -4.54392E-07 |
| 4 | 0.219663 | -2.86855E-04 | -6.99632E-06 | -8.83949E-07 | 7.85818E-09 |
| 5 | -0.296758 | -1.06986E-04 | -2.35967E-06 | 6.52256E-08 | -4.93713E-10 |
| 6 | -2064.763 | -7.51705E-05 | 8.45288E-07 | -4.22464E-09 | 5.07331E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.39 | mm | 0.106 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 34.19 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 49.6 | mm | 0.198 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the first term of the asphere as a Y², which is a misprint for a Y⁴.

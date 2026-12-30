# Macro lens with image stabilizer, magnification 0 to -1, 100 mm

- lens: US5598299A/numerical-example-1
- source: US5598299A
- example: Numerical Example 1 in text.md
- type: macro lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 71.691 to 100.03
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon that goes to life size. Its first group moves forward to focus, and a part of
the second group moves sideways to steady the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | magnification | object distance | d13 | d23 |
|---|---|---|---|---|---|
| 1 | 100.03 | not given | infinity | 2.5 | 42.20427 |
| 2 | 71.691 | -1 | 148.58 | 42.176 | 42.15677 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.45 | 4.5 | 1.6968 / 55.5 | element 1 |
| 2 | -656.97 | 0.2 | air |  |
| 3 | 37.35 | 3.5 | 1.7859 / 44.2 | element 2 |
| 4 | 70.62 | 0.3 | air |  |
| 5 | 39.68 | 3.5 | 1.7859 / 44.2 | element 3 |
| 6 | 67.52 | 1.2 | air |  |
| 7 | 121.84 | 1.8 | 1.80518 / 25.4 | element 4 |
| 8 | 24.87 | 16 | air |  |
| 9 | -34.06 | 1.8 | 1.69895 / 30.1 | element 5 |
| 10 | -78.7 | 3.5 | 1.8061 / 41 | element 6 |
| 11 | -39.02 | 0.2 | air |  |
| 12 | 351.98 | 2.5 | 1.7859 / 44.2 | element 7 |
| 13 | -98.37 | d13 | air |  |
| 14 | -1272.56 | 3.5 | 1.80518 / 25.4 | element 8 |
| 15 | -29.07 | 1.5 | 1.7725 / 49.6 | element 9 |
| 16 | 34.98 | 3.5 | air |  |
| 17 | -77.45 | 1.5 | 1.6516 / 58.5 | element 10 |
| 18 | 77.58 | 2.5 | air |  |
| 19 | 66.06 | 4.5 | 1.6968 / 55.5 | element 11 |
| 20 | -91.9 | 0.2 | air |  |
| 21 | 66.51 | 1.8 | 1.80518 / 25.4 | element 12 |
| 22 | 31.53 | 6.5 | 1.60311 / 60.7 | element 13 |
| 23 | -199.11 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of the first group divided by that of the lens | surfaces 1 to 13, at infinity | 0.63 |  | 0.004 | printed | (1) of Table 1, text.md |
| f_group2a | focal length of the front part of the second group divided by that of the lens | surfaces 14 to 18, at infinity | -0.25 |  | 0.002 | printed | (3) of Table 1, text.md; the sign is not printed |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The table gives 100.0 mm. The printed ratios of
  the focal lengths of the groups agree with it.
- For the closest object the first group (surfaces 1 to 13) moves forward by 0.630 times its focal
  length, the printed value. The object distance is calculated for the printed magnification of -1;
  the image then stays in its plane within 0.05 mm.
- Surfaces 14 to 18 move sideways to steady the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.

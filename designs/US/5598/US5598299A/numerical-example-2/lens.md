# Macro lens with image stabilizer, magnification 0 to -1, 100 mm

- lens: US5598299A/numerical-example-2
- source: US5598299A
- example: Numerical Example 2 in text.md
- type: macro lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 72.355 to 100.04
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
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | magnification | object distance | d10 | d20 |
|---|---|---|---|---|---|
| 1 | 100.04 | not given | infinity | 2.5 | 42.79006 |
| 2 | 72.355 | -1 | 148.95 | 42.091 | 42.80948 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.52 | 5.5 | 1.7859 / 44.2 | element 1 |
| 2 | -270.61 | 0.2 | air |  |
| 3 | 40.87 | 4.5 | 1.7859 / 44.2 | element 2 |
| 4 | 161.56 | 2 | air |  |
| 5 | -287.15 | 1.8 | 1.80518 / 25.4 | element 3 |
| 6 | 34.75 | 16 | air |  |
| 7 | 4327.56 | 1.8 | 1.69895 / 30.1 | element 4 |
| 8 | 46.73 | 2 | air |  |
| 9 | 60.05 | 4 | 1.8061 / 41 | element 5 |
| 10 | -70.35 | d10 | air |  |
| 11 | 194.63 | 3.5 | 1.80518 / 25.4 | element 6 |
| 12 | -45.84 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 30.78 | 4 | air |  |
| 14 | -54.38 | 1.5 | 1.6516 / 58.5 | element 8 |
| 15 | 86.55 | 2.5 | air |  |
| 16 | 70.87 | 4.5 | 1.6968 / 55.5 | element 9 |
| 17 | -87.16 | 0.2 | air |  |
| 18 | 67.07 | 1.8 | 1.80518 / 25.4 | element 10 |
| 19 | 35.41 | 6.5 | 1.60311 / 60.7 | element 11 |
| 20 | -164.77 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of the first group divided by that of the lens | surfaces 1 to 10, at infinity | 0.629 |  | 0.004 | printed | (1) of Table 1, text.md |
| f_group2a | focal length of the front part of the second group divided by that of the lens | surfaces 11 to 15, at infinity | -0.244 |  | 0.002 | printed | (3) of Table 1, text.md; the sign is not printed |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The table gives 100.0 mm. The printed ratios of
  the focal lengths of the groups agree with it.
- For the closest object the first group (surfaces 1 to 10) moves forward by 0.629 times its focal
  length, the printed value. The object distance is calculated for the printed magnification of -1;
  the image then stays in its plane within 0.05 mm.
- Surfaces 11 to 15 move sideways to steady the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.

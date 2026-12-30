# Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.4

- lens: US4818083A/embodiment-9
- source: US4818083A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 34.097 | 18.71 | 4.62 | 1.07366 |
| 2 | 29 | not given | not given | 20.175 | 14.922 | 16.296 | 7.034 | 1.073838 |
| 3 | 72 | 1.4 | not given | 34.097 | 1 | 20.33 | 3 | 1.073766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.1071 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 58.7963 | 10.3 | 1.60311 / 60.7 | element 2 |
| 3 | -182.7541 | 0.15 | air |  |
| 4 | 42.7525 | 6.7 | 1.6968 / 55.52 | element 3 |
| 5 | 116.4808 | d5 | air |  |
| 6 | 79.8595 | 1 | 1.834 / 37.16 | element 4 |
| 7 | 16.8977 | 6.5 | air |  |
| 8 | -21.0692 | 1 | 1.6779 / 55.33 | element 5 |
| 9 | 27.9713 | 3.8 | 1.84666 / 23.78 | element 6 |
| 10 | -85.4768 | d10 | air |  |
| 11 | 93.5629 | 3.4 | 1.834 / 37.16 | element 7 |
| 12 | -58.2455 | 0.15 | air |  |
| 13 | 42.6717 | 2.5 | 1.834 / 37.16 | element 8 |
| 14 | 263.3215 | 2 | air |  |
| 15 | -47.098 | 1.2 | 1.84666 / 23.78 | element 9 |
| 16 | 89.1812 | 1.8 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 218.8046 | 3.8 | 1.7725 / 49.66 | element 10 |
| 19 | -37.4666 | 0.15 | air |  |
| 20 | 28.8015 | 6.6 | 1.6968 / 55.52 | element 11 |
| 21 | -27.3008 | 1.2 | 1.84666 / 23.78 | element 12 |
| 22 | 144.0063 | d22 | air |  |
| 23 | infinity | 14 | 1.51633 / 64.15 |  |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 6 | 1.51633 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72. The
  image stays in place in all three positions (within 0.003 mm) with the numbers as printed, and all
  embodiments of the patent differ in the same way, so the printed focal lengths are nominal values
  and not a sign of a misprint. The tolerance is wide for this reason.
- Corrected on 2026-12-30: the Abbe number of surface 21 is 23.78, not 223.78. The patent prints
  223.78. The other lenses of this patent print 23.78 for the same index. Of 2368 patents in
  LensAtlas with this index, 2365 print an Abbe number within 0.25 of 23.78. The focus for blue and
  red light (486 and 656 nm) then differs by 0.73 % of the focal length instead of 5.5 %.

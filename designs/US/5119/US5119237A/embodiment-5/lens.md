# Zoom lens, 9 elements, 10.3 to 26.19 mm, f/2.33 to 2.67

- lens: US5119237A/embodiment-5
- source: US5119237A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 26.19
- f_number: 2.33 to 2.67
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 10.3 to 26.19 mm at f/2.33 to 2.67, with a half field
of 22.2 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.33 | 22.2 | 1 | 10.062 | 4.213 | 1 | 1.27696 |
| 2 | 16.41 | not given | not given | 5.595 | 5.467 | 2.741 | 2.472 | 1.277111 |
| 3 | 26.19 | 2.67 | 9.1 | 10.062 | 1 | 1.8 | 3.413 | 1.27699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.5444 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.6418 | 0.27 | air |  |
| 3 | 17.3749 | 4 | 1.6968 / 55.52 | element 2 |
| 4 | -69.0299 | d4 | air |  |
| 5 | 395.7212 | 0.9 | 1.72 / 50.25 | element 3 |
| 6 | 11.8571 | 1.74 | air |  |
| 7 | -10.3805 | 0.8 | 1.6228 / 57.06 | element 4 |
| 8 | 17.2915 | 1.85 | 1.84666 / 23.78 | element 5 |
| 9 | -62.4366 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.84 | 2.5 | 1.6968 / 55.52 | element 6 |
| 12 | -31.027 | 0.2 | air |  |
| 13 | 12.3184 | 3.9771 | 1.60311 / 60.7 | element 7 |
| 14 | -40.7505 | 0.36 | air |  |
| 15 | -15.8226 | 5.5621 | 1.80518 / 25.43 | element 8 |
| 16 | 8.5694 | 0.66 | air |  |
| 17 | 23.6229 | 3 | 1.834 / 37.16 | element 9 |
| 18 | -14.6232 | d18 | air |  |
| 19 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 20 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 21 | infinity | 2.6 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 16.41 | mm | 0.0656 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

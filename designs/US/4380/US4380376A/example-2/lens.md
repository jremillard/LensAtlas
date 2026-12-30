# Zoom lens, 13 elements, 36 to 103 mm

- lens: US4380376A/example-2
- source: US4380376A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 103
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 36 to 103 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36 | not given | not given | 0.277 | 32.7848 | 51.550083 |
| 2 | 61 | not given | not given | 15.277 | 16.267 | 57.072337 |
| 3 | 103 | not given | not given | 33.277 | 1.058 | 49.282132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.74901 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 74.19608 | 1.78 | air |  |
| 3 | 76.4552 | 7.64 | 1.618 / 63.4 | element 2 |
| 4 | -191.93288 | 0.15 | air |  |
| 5 | 46.17825 | 4.1 | 1.6516 / 58.6 | element 3 |
| 6 | 104.75431 | d6 | air |  |
| 7 | 224.21886 | 1 | 1.7859 / 44.2 | element 4 |
| 8 | 29.9093 | 2.61 | air |  |
| 9 | 122.22262 | 3.5 | 1.80518 / 25.4 | element 5 |
| 10 | -39.06172 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 27.36909 | 4.81 | air |  |
| 12 | 32.70868 | 1.65 | 1.84666 / 23.9 | element 7 |
| 13 | 72.39283 | d13 | air |  |
| 14 | 38.52506 | 4 | 1.618 / 63.4 | element 8 |
| 15 | 320.6176 | 0.15 | air |  |
| 16 | 30.50763 | 4.43 | 1.618 / 63.4 | element 9 |
| 17 | 113.3606 | 5.82 | air |  |
| 18 | -65.6631 | 4.09 | 1.69895 / 30.1 | element 10 |
| 19 | 28.16587 | 4.04 | air |  |
| 20 | 8990.92661 | 3.41 | 1.62041 / 60.3 | element 11 |
| 21 | -33.3184 | 1.17 | air |  |
| 22 | 53.60101 | 1.2 | 1.5927 / 35.3 | element 12 |
| 23 | 33.95955 | 5.78 | 1.6968 / 55.5 | element 13 |
| 24 | 223.72286 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.305 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.412 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Misprint corrected: the radius of surface 8 is printed as 129.909 and taken as 29.9093. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.

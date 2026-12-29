# Zoom lens, 16 elements, 28.9 to 101.53 mm, f/3.63 to 4.67

- lens: US6147810A/example-3
- source: US6147810A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.53
- f_number: 3.63 to 4.67
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having focusing subunit in second
lens unit and optical apparatus equipped with the same". It has 16 elements with spherical surfaces
only. The focal length is 28.9 to 101.53 mm at f/3.63 to 4.67, with a half field of 36.8 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d21 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.63 | 36.8 | 0.5 | 2.21 | 15.52 | 2.31 | 8.12 | 41.54803 |
| 2 | 50 | not given | not given | 11.26 | 2.91 | 8.99 | 7.14 | 3.29 | 48.89932 |
| 3 | 101.53 | 4.67 | 12.05 | 26.01 | 5.87 | 2.26 | 10.18 | 0.25 | 55.78667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.387 | 2 | 1.846659 / 23.8 | element 1 |
| 2 | 53.704 | 6.45 | 1.696797 / 55.5 | element 2 |
| 3 | 285.841 | 0.12 | air |  |
| 4 | 45.288 | 5.5 | 1.696797 / 55.5 | element 3 |
| 5 | 133.19 | d5 | air |  |
| 6 | 67.158 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 17.316 | 4.75 | air |  |
| 8 | -214.243 | 1.5 | 1.698947 / 30.1 | element 5 |
| 9 | -142.144 | d9 | air |  |
| 10 | -65.466 | 1.1 | 1.882997 / 40.8 | element 6 |
| 11 | 22.588 | 1.72 | air |  |
| 12 | 25.191 | 2.99 | 1.846658 / 23.9 | element 7 |
| 13 | -81.927 | 0.36 | air |  |
| 14 | -50.106 | 1.1 | 1.806098 / 41 | element 8 |
| 15 | 155.874 | d15 | air |  |
| 16 | infinity | 0 | air | stop |
| 17 | 25.211 | 1.2 | 1.846659 / 23.8 | element 9 |
| 18 | 13.902 | 5.41 | 1.603112 / 60.7 | element 10 |
| 19 | -71.675 | 0.12 | air |  |
| 20 | 28.195 | 1.75 | 1.772499 / 49.6 | element 11 |
| 21 | 54.525 | d21 | air |  |
| 22 | -53.616 | 3.21 | 1.755199 / 27.5 | element 12 |
| 23 | -12.463 | 1.1 | 1.804 / 46.6 | element 13 |
| 24 | -632.315 | d24 | air |  |
| 25 | 304.344 | 5.06 | 1.48749 / 70.2 | element 14 |
| 26 | -18.198 | 0.12 | air |  |
| 27 | 72.084 | 2.66 | 1.696797 / 55.5 | element 15 |
| 28 | -69.699 | 2.75 | air |  |
| 29 | -18.477 | 1.4 | 1.846659 / 23.8 | element 16 |
| 30 | -74.753 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 101.53 | mm | 0.406 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

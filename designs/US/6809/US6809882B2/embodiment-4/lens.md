# Zoom lens, 9 elements, 2.23 to 4.46 mm, f/1.45 to 1.94

- lens: US6809882B2/embodiment-4
- source: US6809882B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.23 to 4.46
- f_number: 1.45 to 1.94
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 9
elements with spherical surfaces only. The focal length is 2.23 to 4.46 mm at f/1.45 to 1.94, with a
half field of 60 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 2.23 | 1.45 | 60 | 11.21 | 6.39 | 3.06 | -0.006107 |
| 2 | 3.34 | 1.62 | not given | 5.33 | 4.03 | 5.42 | -0.008689 |
| 3 | 4.46 | 1.94 | not given | 3.56 | 1.67 | 7.78 | -0.004922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.82 | 1 | 1.804 / 46.6 | element 1 |
| 2 | 6.16 | 4.12 | air |  |
| 3 | -75.43 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 13.1 | 1.36 | air |  |
| 5 | 136.78 | 2 | 1.71299 / 53.8 | element 3 |
| 6 | 9.21 | 0.55 | air |  |
| 7 | 10.24 | 2 | 1.84665 / 23.8 | element 4 |
| 8 | 40.9 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 17.51 | 2.18 | 1.804 / 46.6 | element 5 |
| 11 | -29.62 | 0.42 | air |  |
| 12 | 8.92 | 2.73 | 1.62041 / 60.3 | element 6 |
| 13 | 59.98 | 0.63 | air |  |
| 14 | -25.08 | 3 | 1.84665 / 23.8 | element 7 |
| 15 | 7.28 | 0.43 | air |  |
| 16 | 13.47 | 2.93 | 1.62041 / 60.3 | element 8 |
| 17 | -19.72 | 1.5 | air |  |
| 18 | 14.1 | 1.73 | 1.69679 / 55.5 | element 9 |
| 19 | -36.39 | d19 | air |  |
| 20 | infinity | 3.32 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.23 | mm | 0.00892 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.34 | mm | 0.0134 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 4.46 | mm | 0.0178 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

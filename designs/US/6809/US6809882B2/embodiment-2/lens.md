# Zoom lens, 9 elements, 2.24 to 4.48 mm, f/1.45 to 1.97

- lens: US6809882B2/embodiment-2
- source: US6809882B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.24 to 4.48
- f_number: 1.45 to 1.97
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 9
elements with spherical surfaces only. The focal length is 2.24 to 4.48 mm at f/1.45 to 1.97, with a
half field of 59.8 degrees. The table gives 3 positions.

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
| 1 | 2.24 | 1.45 | 59.8 | 8.18 | 5.42 | 3.45 | -0.002199 |
| 2 | 3.36 | 1.64 | not given | 3.59 | 3.55 | 5.33 | -0.006642 |
| 3 | 4.48 | 1.97 | not given | 2.23 | 1.67 | 7.21 | -0.005946 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.08 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 5.8 | 4.35 | air |  |
| 3 | -147.74 | 2 | 1.7725 / 49.6 | element 2 |
| 4 | 12.98 | 0.83 | air |  |
| 5 | 16.72 | 2 | 1.71299 / 53.8 | element 3 |
| 6 | 7.28 | 0.97 | air |  |
| 7 | 7.53 | 2.76 | 1.84665 / 23.8 | element 4 |
| 8 | 11.53 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 15.14 | 1.94 | 1.804 / 46.6 | element 5 |
| 11 | -30.23 | 0.15 | air |  |
| 12 | 7.59 | 2.46 | 1.62041 / 60.3 | element 6 |
| 13 | 29.83 | 0.61 | air |  |
| 14 | -20.56 | 2.5 | 1.84665 / 23.8 | element 7 |
| 15 | 7.06 | 0.41 | air |  |
| 16 | 20.15 | 1.71 | 1.62041 / 60.3 | element 8 |
| 17 | -13.54 | 0.16 | air |  |
| 18 | 10.05 | 1.81 | 1.69679 / 55.5 | element 9 |
| 19 | -37.76 | d19 | air |  |
| 20 | infinity | 3.32 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.24 | mm | 0.00896 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 3.36 | mm | 0.0134 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 4.48 | mm | 0.0179 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 11 elements, 10.3 to 19.4 mm, f/2.8

- lens: US5184223A/embodiment-3
- source: US5184223A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, toroid
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 19.4
- f_number: 2.8
- half_field_deg: 22.2 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic imaging apparatus". It has 11
elements. The first three have surfaces with different radii in the two directions, so that the
image is compressed in height by 1.25 times. The focal length is 10.3 to 19.4 mm at f/2.8, with a
half field of 22.2 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. The patent prints them as
  R and r. Both profiles are circles.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.8 | 22.2 | 0.7 | 11.414 | 3.479 | 3 | 7.81362 |
| 2 | 14.13 | 2.8 | not given | 6.036 | 6.078 | 3.232 | 3.247 | 7.818075 |
| 3 | 19.4 | 2.8 | 12.2 | 11.114 | 1 | 3.45 | 3.029 | 7.822957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -45.1298, x: 262.6357 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | toroid | y: 17.6911, x: 32.1189 | 4 | air |  |
| 3 | toroid | y: 53.7948, x: 35.6036 | 1.9 | 1.72 / 50.25 | element 2 |
| 4 | toroid | y: -67.9744, x: 379.3918 | 0.15 | air |  |
| 5 | toroid | y: 26.3624, x: 29.0961 | 2.1 | 1.762 / 40.1 | element 3 |
| 6 | toroid | y: -36.2692, x: -87967.3801 | d6 | air |  |
| 7 | sphere | 21.8301 | 0.9 | 1.8348 / 37.16 | element 4 |
| 8 | sphere | 9.6697 | 1.92 | air |  |
| 9 | sphere | -13.4708 | 0.8 | 1.6223 / 53.2 | element 5 |
| 10 | sphere | 15.0561 | 2.1 | 1.80518 / 25.43 | element 6 |
| 11 | sphere | -47.9894 | d11 | air |  |
| 12 | sphere | infinity | 1.8 | air | stop |
| 13 | sphere | 23.1921 | 2.3 | 1.801 / 34.97 | element 7 |
| 14 | sphere | -11.6696 | 0.17 | air |  |
| 15 | sphere | -9.4168 | 0.8 | 1.74 / 28.29 | element 8 |
| 16 | sphere | -595.8074 | d16 | air |  |
| 17 | sphere | -147.3997 | 0.8 | 1.84666 / 23.78 | element 9 |
| 18 | sphere | 15.9896 | 0.11 | air |  |
| 19 | sphere | 18.3792 | 3.6 | 1.6968 / 55.52 | element 10 |
| 20 | sphere | -12.9613 | 0.2 | air |  |
| 21 | sphere | 87.411 | 1.9 | 1.6968 / 55.52 | element 11 |
| 22 | sphere | -47.4639 | d22 | air |  |
| 23 | sphere | infinity | 1.6 | 1.51633 / 64.15 |  |
| 24 | sphere | infinity | 4.4 | 1.54771 / 62.83 |  |
| 25 | sphere | infinity | 0.5 | air |  |
| 26 | sphere | infinity | 0.6 | 1.51633 / 64.15 |  |
| 27 | sphere | infinity | d27 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length in the XZ plane | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length in the XZ plane | position 2 | 14.13 | mm | 0.0565 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length in the XZ plane | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Embodiment 3 in text.md |
| f_y_1 | focal length in the YZ plane | position 1 | 8.24 | mm | 0.033 | printed | lens table of Embodiment 3 in text.md |
| f_y_3 | focal length in the YZ plane | position 3 | 15.53 | mm | 0.0621 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image height is 4.2 in x (22.2 to 12.2 degrees) and corresponds to 3.36 in y, where the image
  is compressed.

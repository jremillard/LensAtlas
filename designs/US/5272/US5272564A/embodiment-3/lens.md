# Zoom lens, 13 elements, 135 to 405 mm, f/5.6

- lens: US5272564A/embodiment-3
- source: US5272564A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 135 to 405
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 13
elements with spherical surfaces only. The focal length is 135 to 405 mm at f/5.6. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 135 | 5.6 | not given | 4.219 | 57.577 | 40.202 | 88.444306 |
| 2 | 270 | 5.6 | not given | 65.516 | 33.792 | 2.69 | 88.440591 |
| 3 | 405.001 | 5.6 | not given | 85.949 | 10.006 | 6.044 | 88.435454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148 | 10 | 1.49782 / 82.6 | element 1 |
| 2 | -1118.658 | 22.063 | air |  |
| 3 | 119 | 4 | 1.80411 / 46.4 | element 2 |
| 4 | 78.644 | 10 | 1.49782 / 82.6 | element 3 |
| 5 | 1063.839 | 9.369 | air |  |
| 6 | -1100 | 4 | 1.7495 / 35.2 | element 4 |
| 7 | 400.802 | d7 | air |  |
| 8 | -1000 | 3.38 | 1.67003 / 47.1 | element 5 |
| 9 | 61.167 | 8 | air |  |
| 10 | -68 | 3.38 | 1.6935 / 53.8 | element 6 |
| 11 | 79 | 4.72 | 1.86074 / 23 | element 7 |
| 12 | -548.723 | d12 | air |  |
| 13 | 187 | 6 | 1.5186 / 70.1 | element 8 |
| 14 | -47 | 3.78 | 1.80384 / 33.9 | element 9 |
| 15 | -81.324 | d15 | air |  |
| 16 | 64.7 | 6.75 | 1.49782 / 82.6 | element 10 |
| 17 | -555 | 11 | air |  |
| 18 | -600 | 4.05 | 1.7552 / 27.6 | element 11 |
| 19 | 343.422 | 55.35 | air |  |
| 20 | 165.375 | 5.4 | 1.60717 / 40.4 | element 12 |
| 21 | -659.505 | 5.8 | air |  |
| 22 | -44.5 | 4.05 | 1.48749 / 70.2 | element 13 |
| 23 | -95.754 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 270 | mm | 1.08 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 405.001 | mm | 1.62 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop on the object side of the fourth lens group, without a
  distance. So the front surface of that group is taken. A second, fixed stop stands inside the
  group.

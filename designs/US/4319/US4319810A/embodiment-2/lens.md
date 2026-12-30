# Copying lens, 8 elements, 100 mm, f/5.6

- lens: US4319810A/embodiment-2
- source: US4319810A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A copying lens by Nippon Kogaku K.K. from the patent "Four-group lens". It has 8 elements with
spherical surfaces only. The focal length is 100 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d3 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1078.19 | not given | 5.6 | 1.239 | 1.762 | 88.499447 |
| 2 | 578.14 | 100 | 5.6 | 1.429 | 1.572 | 98.742746 |
| 3 | 277.651 | not given | 5.6 | 1.953 | 1.048 | 129.437204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.354 | 8.432 | 1.62541 / 56.9 | element 1 |
| 2 | -192.942 | 2 | 1.52928 / 51.1 | element 2 |
| 3 | 18.122 | d3 | air |  |
| 4 | 28.298 | 1.191 | 1.51871 / 64.2 | element 3 |
| 5 | 12.406 | 3.811 | 1.50038 / 81.9 | element 4 |
| 6 | 42.4 | 3.335 | air |  |
| 7 | infinity | 3.335 | air | stop |
| 8 | -42.4 | 3.811 | 1.50038 / 81.9 | element 5 |
| 9 | -12.406 | 2.477 | 1.51871 / 64.2 | element 6 |
| 10 | -26.607 | d10 | air |  |
| 11 | -18.122 | 2 | 1.52928 / 51.1 | element 7 |
| 12 | 192.942 | 8.623 | 1.62541 / 56.9 | element 8 |
| 13 | -25.363 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| magnification_1 | magnification | position 1 | -0.1 |  | 0.0008 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.2 |  | 0.0008 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.0008 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnifications 1/10, 1/5 and 1/2. The lens is
  designed for 1/5.
- Stop: the text puts it between the second and the third lens group, which are mirror images of
  each other. The middle of the space is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
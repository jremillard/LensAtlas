# Zoom lens, 14 elements, 61.5 to 52.054 mm, f/2.06 to 4.1

- lens: US8305692B2/embodiment-3
- source: US8305692B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 61.5 to 52.054
- f_number: 2.06 to 4.1
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Macro lens". It has 14 elements with spherical
surfaces only. The focal length is 61.5 to 52.054 mm at f/2.06 to 4.1, with a half field of 13.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.5.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d9 | d14 | d15 | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 2.06 | 13.3 | infinity | 1.4753 | 17.3917 | 13.0541 | 1.8367 | 1.6322 | 41.780182 |
| 2 | 65.4478 | 2.46 | not given | 334.384 | 4.6241 | 14.2429 | 9.8539 | 2.4671 | 4.202 | 41.780185 |
| 3 | 52.0543 | 4.1 | not given | 105.92 | 17.4561 | 1.4109 | 1.5 | 1.5247 | 13.4983 | 41.780329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 768.0472 | 2.7025 | 1.84666 / 23.8 | element 1 |
| 2 | -174.5025 | 0.2 | air |  |
| 3 | 127.4427 | 3.4178 | 1.7725 / 49.6 | element 2 |
| 4 | -240.3804 | 0.2 | air |  |
| 5 | 47.3966 | 6.4926 | 1.497 / 81.6 | element 3 |
| 6 | -59.7182 | 1.2 | 1.7552 / 27.5 | element 4 |
| 7 | 64.1599 | 0.2 | air |  |
| 8 | 34.5989 | 4.1418 | 1.497 / 81.6 | element 5 |
| 9 | -405.6511 | d9 | air |  |
| 10 | -143.0085 | 1.2 | 1.79952 / 42.2 | element 6 |
| 11 | 23.6776 | 3.809 | air |  |
| 12 | -50.7368 | 1 | 1.5168 / 64.2 | element 7 |
| 13 | 28.2461 | 3.4956 | 1.84666 / 23.8 | element 8 |
| 14 | 330.4577 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 261.3541 | 3.686 | 1.7725 / 49.6 | element 9 |
| 17 | -52.7176 | 0.2 | air |  |
| 18 | 56.5729 | 4.6983 | 1.7725 / 49.6 | element 10 |
| 19 | -63.2645 | 1.2 | 1.76182 / 26.5 | element 11 |
| 20 | 36.4947 | d20 | air |  |
| 21 | 49.7242 | 4.6009 | 1.713 / 53.9 | element 12 |
| 22 | -82.0371 | d22 | air |  |
| 23 | -62.0861 | 1 | 1.60342 / 38 | element 13 |
| 24 | 35.0991 | 2.8655 | 1.84666 / 23.8 | element 14 |
| 25 | 89.9241 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 65.4478 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 52.0543 | mm | 0.208 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, object distance.
- The positions after the first are close-up focus positions at about 1:5 and 1:1. Their object
  distances are not printed; they are computed so that the image stays at the infinity back focus,
  giving from surface 1 334.4 (m = -0.198) and 105.9 (m = -0.996). The close-up F-numbers are
  effective values.
- Field: the plots of the patent are labelled up to this height.

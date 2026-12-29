# Zoom lens, 15 elements, 61.5 to 55.218 mm, f/2.06 to 4.1

- lens: US8305692B2/embodiment-2
- source: US8305692B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 61.5 to 55.218
- f_number: 2.06 to 4.1
- half_field_deg: 13.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Macro lens". It has 15 elements with spherical
surfaces only. The focal length is 61.5 to 55.218 mm at f/2.06 to 4.1, with a half field of 13.25
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.5.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d9 | d17 | d18 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 2.06 | 13.25 | infinity | 1 | 19.8528 | 7.65 | 1.0037 | 41.763066 |
| 2 | 55.2183 | 4.1 | not given | 110.861 | 19.4981 | 1.3546 | 1.5 | 7.1537 | 41.763341 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 440.6688 | 3.6941 | 1.713 / 53.8 | element 1 |
| 2 | -139.1139 | 0.2 | air |  |
| 3 | 80.4222 | 3.4057 | 1.6968 / 55.5 | element 2 |
| 4 | 559.9578 | 0.2 | air |  |
| 5 | 41.0752 | 4.6664 | 1.6968 / 55.5 | element 3 |
| 6 | 259.6353 | 0.4609 | air |  |
| 7 | 1284.054 | 1.2 | 1.78472 / 25.7 | element 4 |
| 8 | 30.2238 | 4.386 | 1.7725 / 49.6 | element 5 |
| 9 | 175.0786 | d9 | air |  |
| 10 | 104.2604 | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | 24.7276 | 3.7488 | air |  |
| 12 | -57.9805 | 1 | 1.61272 / 58.8 | element 7 |
| 13 | 22.0041 | 0.9339 | air |  |
| 14 | 26.3458 | 4.1293 | 1.84666 / 23.8 | element 8 |
| 15 | -133.2816 | 0.9854 | air |  |
| 16 | -42.6266 | 1 | 1.8061 / 33.3 | element 9 |
| 17 | 508.8701 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 2776.4246 | 3.5072 | 1.79952 / 42.2 | element 10 |
| 20 | -48.9393 | 0.2 | air |  |
| 21 | 80.8759 | 1.2 | 1.78472 / 25.7 | element 11 |
| 22 | 27.6346 | 5.587 | 1.497 / 81.6 | element 12 |
| 23 | -111.9208 | 0.2 | air |  |
| 24 | 60.7002 | 5.1241 | 1.497 / 81.6 | element 13 |
| 25 | -43.4654 | d25 | air |  |
| 26 | -48.5519 | 1 | 1.6727 / 32.1 | element 14 |
| 27 | 23.3187 | 4.6792 | 1.84666 / 23.8 | element 15 |
| 28 | 89.1954 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 55.2183 | mm | 0.221 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, object distance.
- The positions after the first are close-up focus positions at about 1:1. Their object distances
  are not printed; they are computed so that the image stays at the infinity back focus, giving from
  surface 1 110.9 (m = -0.997). The close-up F-numbers are effective values.
- Field: the plots of the patent are labelled up to this height.

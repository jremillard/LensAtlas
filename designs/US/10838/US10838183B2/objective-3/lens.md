# Microscope objective 40x NA 0.93, 13 elements, 4.5 mm

- lens: US10838183B2/objective-3
- source: US10838183B2
- example: Objective 3, in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.93
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Dry objective". It magnifies 40 times
with a tube lens of 180 mm and needs no liquid. It has 13 elements with spherical surfaces only. The
focal length is 4.5 mm, the numerical aperture on the side of the specimen 0.93. A correction collar
moves a group inside the objective to suit the thickness of the cover glass. The table gives 3
settings, for cover glasses of 0.17, 0.11 and 0.23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.37.
- Field: not given in the text.
- Specimen at the printed distance, the last thickness.

| position | focal length | d15 | d18 | d22 | d23 |
|---|---|---|---|---|---|
| 1 | 4.5 | 0.867 | 0.94 | 0.47 | 0.17 |
| 2 | not given | 0.341 | 1.466 | 0.496 | 0.11 |
| 3 | not given | 1.466 | 0.341 | 0.445 | 0.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6782 | 2.351 | 1.74341 / 32.26 | element 1, patent surface 24 |
| 2 | 12.2198 | 1.985 | air | patent surface 23 |
| 3 | 28.3272 | 1.129 | 1.75844 / 52.32 | element 2, patent surface 22 |
| 4 | 4.8862 | 2.985 | air | patent surface 21 |
| 5 | -5.6909 | 1 | 1.64132 / 42.41 | element 3, patent surface 20 |
| 6 | 9.8031 | 5.38 | 1.57098 / 71.3 | element 4, patent surface 19 |
| 7 | -10.0874 | 3.648 | air | patent surface 18 |
| 8 | 18.1577 | 5.301 | 1.43985 / 94.93 | element 5, patent surface 17 |
| 9 | -8.4461 | 1.55 | 1.74435 / 52.64 | element 6, patent surface 16 |
| 10 | -27.0695 | 0.196 | air | patent surface 15 |
| 11 | 39.0636 | 2.402 | 1.43985 / 94.93 | element 7, patent surface 14 |
| 12 | -34.1927 | 0.196 | air | patent surface 13 |
| 13 | 9.6242 | 6.133 | 1.43985 / 94.93 | element 8, patent surface 12 |
| 14 | -17.2319 | 1.5 | 1.64132 / 42.41 | element 9, patent surface 11 |
| 15 | 1734.7605 | d15 | air | patent surface 10 |
| 16 | 20.4682 | 3.01 | 1.43985 / 94.93 | element 10, patent surface 9 |
| 17 | -12.9772 | 1.2 | 1.64132 / 42.41 | element 11, patent surface 8 |
| 18 | 698.7307 | d18 | air | patent surface 7 |
| 19 | 10.6072 | 1.991 | 1.43985 / 94.93 | element 12, patent surface 6 |
| 20 | 23.066 | 0.2 | air | patent surface 5 |
| 21 | 2.7056 | 3.049 | 1.77621 / 49.6 | element 13, patent surface 4 |
| 22 | 2.5241 | d22 | air | patent surface 3 |
| 23 | infinity | d23 | 1.52626 / 54.41 | cover glass, patent surface 2 |
| 24 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.02 | printed | lens table of Objective 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0 | mm | 0.005 | printed | lens table of Objective 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0 | mm | 0.005 | printed | lens table of Objective 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0 | mm | 0.005 | printed | lens table of Objective 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also lists the numbers for the h line. The index 1.52626 of the cover glass is its
  printed index at the e line.
- The positions are settings of the correction collar. The light leaves the specimen parallel at all
  three, which proves the table.

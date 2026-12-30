# Microscope objective 40x NA 0.93, 13 elements, 4.5 mm

- lens: US10838183B2/objective-4
- source: US10838183B2
- example: Objective 4, in text.md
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

| position | focal length | d13 | d16 | d20 | d21 |
|---|---|---|---|---|---|
| 1 | 4.5 | 0.805 | 0.843 | 0.414 | 0.17 |
| 2 | not given | 0.33 | 1.318 | 0.453 | 0.11 |
| 3 | not given | 1.318 | 0.33 | 0.375 | 0.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.7132 | 3.264 | 1.7434 / 32.33 | element 1, patent surface 22 |
| 2 | -14.1964 | 2.201 | 1.72407 / 41.98 | element 2, patent surface 21 |
| 3 | 4.5196 | 2.818 | air | patent surface 20 |
| 4 | -8.1177 | 2.037 | 1.64132 / 42.41 | element 3, patent surface 19 |
| 5 | 11.5061 | 4.515 | 1.49846 / 81.54 | element 4, patent surface 18 |
| 6 | -12.674 | 0.406 | air | patent surface 17 |
| 7 | 25.4706 | 4.568 | 1.43986 / 94.66 | element 5, patent surface 16 |
| 8 | -8.5096 | 1.55 | 1.48915 / 70.23 | element 6, patent surface 15 |
| 9 | 12.0308 | 6.101 | 1.43986 / 94.66 | element 7, patent surface 14 |
| 10 | -12.6709 | 0.3 | air | patent surface 13 |
| 11 | 9.9326 | 6.023 | 1.43986 / 94.66 | element 8, patent surface 12 |
| 12 | -19.8789 | 1.5 | 1.61664 / 44.49 | element 9, patent surface 11 |
| 13 | 140.6354 | d13 | air | patent surface 10 |
| 14 | 17.8903 | 3.454 | 1.43986 / 94.66 | element 10, patent surface 9 |
| 15 | -13.572 | 1.2 | 1.64132 / 42.41 | element 11, patent surface 8 |
| 16 | 40.3151 | d16 | air | patent surface 7 |
| 17 | 5.4671 | 2.347 | 1.57098 / 71.3 | element 12, patent surface 6 |
| 18 | 8.1942 | 0.2 | air | patent surface 5 |
| 19 | 3.2763 | 3.421 | 1.77621 / 49.6 | element 13, patent surface 4 |
| 20 | 2.9988 | d20 | air | patent surface 3 |
| 21 | infinity | d21 | 1.52626 / 54.41 | cover glass, patent surface 2 |
| 22 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.02 | printed | lens table of Objective 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0 | mm | 0.005 | printed | lens table of Objective 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0 | mm | 0.005 | printed | lens table of Objective 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0 | mm | 0.005 | printed | lens table of Objective 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also lists the numbers for the h line. The index 1.52626 of the cover glass is its
  printed index at the e line.
- The positions are settings of the correction collar. The light leaves the specimen parallel at all
  three, which proves the table.

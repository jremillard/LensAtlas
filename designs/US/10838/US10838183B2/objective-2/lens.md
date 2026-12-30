# Microscope objective 40x NA 0.93, 13 elements, 4.5 mm

- lens: US10838183B2/objective-2
- source: US10838183B2
- example: Objective 2, in text.md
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

| position | focal length | d14 | d17 | d21 | d22 |
|---|---|---|---|---|---|
| 1 | 4.5 | 0.749 | 0.771 | 0.412 | 0.17 |
| 2 | not given | 0.33 | 1.19 | 0.441 | 0.11 |
| 3 | not given | 1.19 | 0.33 | 0.383 | 0.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.0354 | 2.152 | 1.7434 / 32.33 | element 1, patent surface 23 |
| 2 | 11.0502 | 0.893 | air | patent surface 22 |
| 3 | 8.5 | 1.139 | 1.48915 / 70.23 | element 2, patent surface 21 |
| 4 | 4.6923 | 4.57 | air | patent surface 20 |
| 5 | -7.4458 | 1 | 1.83945 / 42.74 | element 3, patent surface 19 |
| 6 | 6.494 | 4.859 | 1.43986 / 94.66 | element 4, patent surface 18 |
| 7 | -12.5725 | 0.3 | air | patent surface 17 |
| 8 | 29.839 | 4.019 | 1.43986 / 94.66 | element 5, patent surface 16 |
| 9 | -7.3633 | 1.55 | 1.48915 / 70.23 | element 6, patent surface 15 |
| 10 | 10.5608 | 6.821 | 1.43986 / 94.66 | element 7, patent surface 14 |
| 11 | -11.828 | 0.3 | air | patent surface 13 |
| 12 | 10.4133 | 6.717 | 1.43986 / 94.66 | element 8, patent surface 12 |
| 13 | -15.5448 | 1.5 | 1.61664 / 44.49 | element 9, patent surface 11 |
| 14 | -85.7763 | d14 | air | patent surface 10 |
| 15 | 14.336 | 3.819 | 1.43986 / 94.66 | element 10, patent surface 9 |
| 16 | -12.9024 | 1.2 | 1.64132 / 42.41 | element 11, patent surface 8 |
| 17 | 45.6337 | d17 | air | patent surface 7 |
| 18 | 5.4784 | 2.453 | 1.57098 / 71.3 | element 12, patent surface 6 |
| 19 | 6.7497 | 0.2 | air | patent surface 5 |
| 20 | 3.173 | 3.47 | 1.77621 / 49.6 | element 13, patent surface 4 |
| 21 | 2.9851 | d21 | air | patent surface 3 |
| 22 | infinity | d22 | 1.52626 / 54.41 | cover glass, patent surface 2 |
| 23 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.02 | printed | lens table of Objective 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0 | mm | 0.005 | printed | lens table of Objective 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0 | mm | 0.005 | printed | lens table of Objective 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0 | mm | 0.005 | printed | lens table of Objective 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also lists the numbers for the h line. The index 1.52626 of the cover glass is its
  printed index at the e line.
- The positions are settings of the correction collar. The light leaves the specimen parallel at all
  three, which proves the table.

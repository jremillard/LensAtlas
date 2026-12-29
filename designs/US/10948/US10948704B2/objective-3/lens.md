# Microscope objective, 13 elements, 4.5 mm, NA 0.945

- lens: US10948704B2/objective-3
- source: US10948704B2
- example: Objective 3
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.945
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for a confocal microscope".
It has 13 elements with spherical surfaces only. The focal length is 4.5 mm, the numerical aperture
on the side of the specimen 0.945. A correction collar moves lenses inside the objective to suit the
thickness of the cover glass. The table gives 3 settings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.33.
- Specimen: at the last surface, where the paraxial focus is.

| position | focal length | d0 | d1 | d5 | d8 |
|---|---|---|---|---|---|
| 1 | 4.5 | 0.17 | 0.411 | 0.766 | 0.742 |
| 2 | not given | 0.11 | 0.441 | 1.178 | 0.33 |
| 3 | not given | 0.23 | 0.382 | 0.33 | 1.178 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2219 | 2.219 | 1.7434 / 32.33 | element 1, patent surface 22 |
| 2 | 12.8369 | 0.873 | air | patent surface 21 |
| 3 | 9.3597 | 1.541 | 1.51825 / 64.14 | element 2, patent surface 20 |
| 4 | 4.5391 | 3.857 | air | patent surface 19 |
| 5 | -7.744 | 1 | 1.88815 / 40.76 | element 3, patent surface 18 |
| 6 | 6.1667 | 4.787 | 1.49846 / 81.54 | element 4, patent surface 17 |
| 7 | -13.9497 | 0.3 | air | patent surface 16 |
| 8 | 32.513 | 4.219 | 1.43986 / 94.66 | element 5, patent surface 15 |
| 9 | -6.6859 | 1.55 | 1.48915 / 70.23 | element 6, patent surface 14 |
| 10 | 10.3782 | 6.847 | 1.43986 / 94.66 | element 7, patent surface 13 |
| 11 | -11.6236 | 0.3 | air | patent surface 12 |
| 12 | 10.4578 | 6.788 | 1.43986 / 94.66 | element 8, patent surface 11 |
| 13 | -15.0477 | 1.5 | 1.61664 / 44.49 | element 9, patent surface 10 |
| 14 | -71.1197 | d8 | air | patent surface 9 |
| 15 | 14.198 | 3.875 | 1.43986 / 94.66 | element 10, patent surface 8 |
| 16 | -12.7782 | 1.2 | 1.64132 / 42.41 | element 11, patent surface 7 |
| 17 | 45.764 | d5 | air | patent surface 6 |
| 18 | 5.5255 | 2.241 | 1.57098 / 71.3 | element 12, patent surface 5 |
| 19 | 7.2937 | 0.2 | air | patent surface 4 |
| 20 | 3.3487 | 3.681 | 1.77621 / 49.6 | element 13, patent surface 3 |
| 21 | 3.0339 | d1 | air | patent surface 2 |
| 22 | infinity | d0 | 1.52626 / 54.41 | patent surface 1 |
| 23 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | text before the table: f = 4.500 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 1, the setting for the usual glass.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an object height of 0.20 is 0.6 of the largest one.

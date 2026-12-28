# Zoom lens, 6 elements, 1.72 to 1.64 mm, f/8.11 to 8.12

- lens: US8456767B2/example-1
- source: US8456767B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.72 to 1.64
- f_number: 8.11 to 8.12
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.72 to 1.64 mm at f/8.11 to 8.12. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 1.72 | 8.11 | not given | 18.5 | 0.34 | 1.04 |
| 2 | 1.64 | 8.12 | not given | 5.6 | 0.98 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88815 / 40.76 | element 1 |
| 2 | 1.182 | 0.85 | air |  |
| 3 | -2.465 | 0.66 | 1.88815 / 40.76 | element 2 |
| 4 | -2.451 | d4 | air |  |
| 5 | 1.329 | 0.48 | 1.59143 / 61.14 | element 3 |
| 6 | 1.442 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 5.474 | 0.91 | 1.77621 / 49.6 | element 4 |
| 9 | -5.474 | 0.53 | air |  |
| 10 | infinity | 0.31 | 1.51564 / 75 |  |
| 11 | infinity | 0.53 | air |  |
| 12 | 4.013 | 1.5 | 1.48915 / 70.23 | element 5 |
| 13 | -1.951 | 0.39 | 1.9343 / 18.9 | element 6 |
| 14 | -4.38 | 1.37 | air |  |
| 15 | infinity | 0.4 | 1.52498 / 59.89 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 1 | 1.51825 / 64.14 |  |
| 18 | infinity | 0.65 | 1.50801 / 60 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.72 | mm | 0.00688 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.64 | mm | 0.00656 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.72 mm at position 1: no field angle is given for it.
- Image height 1.72 mm at position 2: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, number
  of surfaces, object distance.
- The two states are ordinary and near observation, with object point distances 18.5 and 5.6 mm,
  taken from surface 1.

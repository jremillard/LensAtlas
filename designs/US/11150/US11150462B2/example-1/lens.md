# Lens with several focus positions, 7 elements, 1.044 to 1.063 mm, f/2.99 to 3.07

- lens: US11150462B2/example-1
- source: US11150462B2
- example: Example 1, TABLE-US-00001 in text.md
- type: lens with several focus positions
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.044 to 1.063
- f_number: 2.99 to 3.07
- half_field_deg: 68.4 to 64
- wavelength_um: 0.5461
- reading: program

## Description

A lens with several focus positions by OLYMPUS CORPORATION from the patent "Objective optical
system". It has 7 elements with spherical surfaces only. The focal length is 1.044 to 1.063 mm at
f/2.99 to 3.07, with a half field of 68.4 to 64 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d10 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1.044 | 2.99 | 68.4 | 26.5 | 0.28 | 1.131 | -0.000253 |
| 2 | 1.063 | 3.07 | 64 | 8.95 | 0.855 | 0.556 | -0.000236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88815 / 40.76 | element 1 |
| 2 | 1.415 | 0.869 | air |  |
| 3 | infinity | 0.62 | 1.523 / 65.13 |  |
| 4 | infinity | 0.38 | air |  |
| 5 | -3.397 | 0.484 | 1.51825 / 64.14 | element 2 |
| 6 | infinity | 2.893 | 1.88815 / 40.76 | element 3 |
| 7 | -4.011 | 0.05 | air |  |
| 8 | 3.732 | 0.795 | 1.48915 / 70.23 | element 4 |
| 9 | infinity | 0.25 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 3.31 | 0.468 | 1.80642 / 34.97 | element 5 |
| 12 | 2.418 | d12 | air |  |
| 13 | 4.145 | 1.622 | 1.77621 / 49.6 | element 6 |
| 14 | -1.677 | 0.5 | 1.93429 / 18.9 | element 7 |
| 15 | -4.343 | 0.842 | air |  |
| 16 | infinity | 2 | 1.51825 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.044 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 68.4 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.063 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 64.0 deg, position 2 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.

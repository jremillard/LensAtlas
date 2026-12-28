# Microscope zoom lens, 13 elements, 120 to 360 mm, f/7.5 to 22.5

- lens: US7362511B2/example-4
- source: US7362511B2
- example: Example 4, TABLE-US-00004 in text.md
- type: microscope zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 120 to 360
- f_number: 7.5 to 22.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Zoom lens system for microscope and
microscope using the same". It has 13 elements with spherical surfaces only. The focal length is 120
to 360 mm at f/7.5 to 22.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 120 | 7.5 | not given | 8.28583 | 27.00298 | 34.93334 |
| 2 | 200 | 12.5 | not given | 39.33951 | 20.02267 | 10.85997 |
| 3 | 360 | 22.5 | not given | 59.60475 | 6.14533 | 4.47207 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 130 | air | stop |
| 2 | 144 | 5 | 1.56907 | element 1 |
| 3 | -75.912 | 2 | 1.749501 | element 2 |
| 4 | -160 | 6 | air |  |
| 5 | infinity | 20 | 1.568829 |  |
| 6 | infinity | 30 | air |  |
| 7 | 32.8011 | 4 | 1.65844 | element 3 |
| 8 | 2823.9336 | 2 | 1.772789 | element 4 |
| 9 | 32.203 | d9 | air |  |
| 10 | -77.8803 | 5.2 | 1.84666 | element 5 |
| 11 | -17.9764 | 1.6 | 1.796681 | element 6 |
| 12 | 80.2323 | 2.1 | air |  |
| 13 | -47.2366 | 2 | 1.796681 | element 7 |
| 14 | -1191.1632 | d14 | air |  |
| 15 | -386.3066 | 7.3 | 1.49782 | element 8 |
| 16 | -42.6991 | 0.5 | air |  |
| 17 | 472.1876 | 9.5 | 1.49782 | element 9 |
| 18 | -39.9454 | 3 | 1.79504 | element 10 |
| 19 | -82.0341 | d19 | air |  |
| 20 | 66.3259 | 3 | 1.787971 | element 11 |
| 21 | 57.5381 | 9.2 | 1.49782 | element 12 |
| 22 | -217.8017 | 20 | air |  |
| 23 | -131.5573 | 3 | 1.620409 | element 13 |
| 24 | -259.2192 | 94.9469 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 120 | mm | 0.48 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 360 | mm | 1.44 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, radii,
  thicknesses, stop.
- The middle F-number follows from the constant 16 mm entrance pupil; only the F-numbers of the two
  ends are printed.

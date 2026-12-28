# Zoom lens, 6 elements, 0.552 to 0.533 mm, f/4.07

- lens: US12181654B2/example-3
- source: US12181654B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.552 to 0.533
- f_number: 4.07
- half_field_deg: 63.8 to 67.95
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system and
endoscope". It has 6 elements with spherical surfaces only. The focal length is 0.552 to 0.533 mm at
f/4.07, with a half field of 63.8 to 67.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d2 | d4 |
|---|---|---|---|---|---|---|
| 1 | 0.552 | 4.07 | 63.8 | 11.75 | 1.013 | 0.347 |
| 2 | 0.533 | 4.07 | 67.95 | 3.11 | 1.222 | 0.138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.16 | 1.88815 / 40.78 | element 1 |
| 2 | 0.6283 | d2 | air |  |
| 3 | -0.9625 | 0.356 | 1.48915 / 70.23 | element 2 |
| 4 | -0.9532 | d4 | air |  |
| 5 | infinity | 0.02 | air | stop |
| 6 | 2.1367 | 0.89 | 1.58482 / 40.75 | element 3 |
| 7 | -2.1367 | 0.18 | air |  |
| 8 | 1.6271 | 0.935 | 1.49846 / 81.54 | element 4 |
| 9 | -1.0356 | 0.223 | 1.97189 / 17.47 | element 5 |
| 10 | -4.1943 | 0.132 | air |  |
| 11 | infinity | 0.3 | 1.523 / 65.13 |  |
| 12 | infinity | 0.33 | air |  |
| 13 | 1.38 | 0.67 | 1.51825 / 64.14 | element 6 |
| 14 | infinity | 0.3898 | 1.507 / 63.26 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.552 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 63.8 deg, position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 0.533 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.

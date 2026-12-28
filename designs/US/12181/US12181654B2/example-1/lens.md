# Zoom lens, 6 elements, 0.569 to 0.551 mm, f/3.12 to 3.11

- lens: US12181654B2/example-1
- source: US12181654B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.569 to 0.551
- f_number: 3.12 to 3.11
- half_field_deg: 61 to 64.9
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system and
endoscope". It has 6 elements with spherical surfaces only. The focal length is 0.569 to 0.551 mm at
f/3.12 to 3.11, with a half field of 61 to 64.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 0.569 | 3.12 | 61 | 20 | 0.26 | 0.595 |
| 2 | 0.551 | 3.11 | 64.9 | 3.15 | 0.4395 | 0.4155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.167 | 1.88815 / 40.76 | element 1 |
| 2 | 0.6092 | 0.4 | air |  |
| 3 | infinity | 0.445 | 1.49557 / 75 |  |
| 4 | infinity | d4 | air |  |
| 5 | -0.8679 | 0.378 | 1.51825 / 64.14 | element 2 |
| 6 | -0.85 | d6 | air |  |
| 7 | infinity | 0.01 | air | stop |
| 8 | 1.9327 | 0.958 | 1.58482 / 40.75 | element 3 |
| 9 | -3.9801 | 0.274 | air |  |
| 10 | 1.612 | 0.953 | 1.49846 / 81.54 | element 4 |
| 11 | -1.1339 | 0.223 | 1.97189 / 17.47 | element 5 |
| 12 | -4.3605 | 0.802 | air |  |
| 13 | 1.2968 | 0.7 | 1.51825 / 64.14 | element 6 |
| 14 | infinity | 0.4 | 1.507 / 63.26 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.569 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.0 deg, position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 0.551 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.

# Zoom lens, 5 elements, 0.557 to 0.543 mm, f/3.53 to 3.52

- lens: US12181654B2/example-4
- source: US12181654B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.557 to 0.543
- f_number: 3.53 to 3.52
- half_field_deg: 63.55 to 65.65
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 0.557 to 0.543 mm at
f/3.53 to 3.52, with a half field of 63.55 to 65.65 degrees. The table gives 2 positions.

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
| 1 | 0.557 | 3.53 | 63.55 | 12 | 0.842 | 0.4636 |
| 2 | 0.543 | 3.52 | 65.65 | 4.67 | 0.952 | 0.3535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.17 | 1.88815 / 40.78 | element 1 |
| 2 | 0.6692 | 0.4 | air |  |
| 3 | infinity | 0.33 | 1.49557 / 75 |  |
| 4 | infinity | d4 | air |  |
| 5 | -0.9478 | 0.4 | 1.51825 / 64.14 | element 2 |
| 6 | -0.9478 | d6 | air |  |
| 7 | infinity | 0.02 | air | stop |
| 8 | 1.6435 | 0.88 | 1.58482 / 40.75 | element 3 |
| 9 | -31.7941 | 0.285 | air |  |
| 10 | 1.2698 | 0.935 | 1.48915 / 70.23 | element 4 |
| 11 | -0.8328 | 0.223 | 1.93429 / 18.9 | element 5 |
| 12 | -2.1041 | 0.61 | air |  |
| 13 | infinity | 0.65 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.38 | 1.507 / 63.26 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.557 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 63.55 deg, position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 0.543 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.

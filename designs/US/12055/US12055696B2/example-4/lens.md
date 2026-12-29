# Camera lens, 8 elements, 0.188 mm, f/3.06

- lens: US12055696B2/example-4
- source: US12055696B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.188
- f_number: 3.06
- half_field_deg: 179
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Set of negative meniscus lenses, wide-angle
optical system, image pickup apparatus, and projection apparatus". It has 8 elements with spherical
surfaces only. The focal length is 0.188 mm at f/3.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 179 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3729 | 0.351 | 1.883 / 40.76 | element 1 |
| 2 | 7.1077 | 2.805 | air |  |
| 3 | 6.4585 | 0.283 | 1.883 / 40.76 | element 2 |
| 4 | 3.5804 | 2.311 | air |  |
| 5 | 5.3734 | 0.3 | 1.883 / 40.76 | element 3 |
| 6 | 1.5445 | 1.8 | air |  |
| 7 | -25.0294 | 1.312 | 1.90781 / 19.55 | element 4 |
| 8 | -1.3892 | 0.3 | 2.0048 / 27.95 | element 5 |
| 9 | 1.3892 | 1.305 | air |  |
| 10 | 2.0155 | 1.071 | 1.93376 / 33.84 | element 6 |
| 11 | -20.1876 | 0.341 | air |  |
| 12 | infinity | 0.105 | air | stop |
| 13 | 1.3475 | 1.208 | 1.7721 / 45.23 | element 7 |
| 14 | -0.5061 | 0.643 | 1.95906 / 17.47 | element 8 |
| 15 | -1.7832 | 0.393 | air |  |
| 16 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.188 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- The object surface is curved (radius 20 mm, 20 mm in front of surface 1). The patent prints a half
  angle of view of 179°.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- Field: the text prints this angle.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 114.4 degrees miss surface 6. The image is not sharp on the axis
  either, so a number of the table is probably misprinted. Which one is not known. The half field
  of 179 degrees itself is meant so: the lens looks almost straight back. The numbers were
  compared with the text and stay as printed.

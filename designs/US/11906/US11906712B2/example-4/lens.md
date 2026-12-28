# Wide-angle lens, 6 elements, 0.422 mm, f/5

- lens: US11906712B2/example-4
- source: US11906712B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.422
- f_number: 5
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system, image pickup
apparatus, and image pickup system". It has 6 elements with spherical surfaces only. The focal
length is 0.422 mm at f/5, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.915 | 0.45 | 1.883 / 40.7 | element 1 |
| 2 | 1.001 | 0.857 | air |  |
| 3 | infinity | 2.732 | 1.883 / 40.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | -2.411 | 1.021 | 1.9229 / 18.9 | element 2 |
| 6 | -2.04 | 0.05 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 1.643 | 1.379 | 1.4387 / 94.9 | element 3 |
| 9 | -1.169 | 0.4 | 1.9229 / 18.9 | element 4 |
| 10 | -2.291 | 0.05 | air |  |
| 11 | 1.559 | 1.02 | 1.883 / 40.7 | element 5 |
| 12 | -1.159 | 0.4 | 1.9229 / 18.9 | element 6 |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 15 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.422 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 0.5 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, object distance.

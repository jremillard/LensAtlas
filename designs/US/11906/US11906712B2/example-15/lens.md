# Wide-angle lens, 8 elements, 0.323 mm, f/3.68

- lens: US11906712B2/example-15
- source: US11906712B2
- example: Example 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.323
- f_number: 3.68
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system, image pickup
apparatus, and image pickup system". It has 8 elements with spherical surfaces only. The focal
length is 0.323 mm at f/3.68, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.071 | 0.45 | 1.883 / 40.7 | element 1 |
| 2 | 1.313 | 1.363 | air |  |
| 3 | -48.229 | 0.3 | 1.883 / 40.7 | element 2 |
| 4 | 1.823 | 0.399 | air |  |
| 5 | infinity | 2.06 | 1.883 / 40.7 |  |
| 6 | infinity | 3.24 | 1.883 / 40.7 |  |
| 7 | infinity | 2.63 | 1.883 / 40.7 |  |
| 8 | infinity | 0.05 | air |  |
| 9 | 2.385 | 0.4 | 1.883 / 40.7 | element 3 |
| 10 | 0.995 | 0.6 | 1.6477 / 33.8 | element 4 |
| 11 | -3.569 | 0.05 | air |  |
| 12 | infinity | 0.05 | air | stop |
| 13 | 1.254 | 0.47 | 1.9229 / 18.9 | element 5 |
| 14 | 0.71 | 0.647 | 1.4387 / 94.9 | element 6 |
| 15 | -1.313 | 0.147 | air |  |
| 16 | -2.568 | 0.4 | 2.0033 / 28.3 | element 7 |
| 17 | 0.837 | 1.188 | 1.883 / 40.7 | element 8 |
| 18 | -1.606 | 0.4 | air |  |
| 19 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 20 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.323 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 0.5 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, object distance.

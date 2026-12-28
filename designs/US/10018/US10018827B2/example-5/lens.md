# Wide-angle lens, 5 elements, 1.038 mm, f/4

- lens: US10018827B2/example-5
- source: US10018827B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.038
- f_number: 4
- half_field_deg: 65.9
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Objective optical system for endoscope".
It has 5 elements with spherical surfaces only. The focal length is 1.038 mm at f/4, with a half
field of 65.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 26.7261 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4537 | 1.88815 / 40.76 | element 1 |
| 2 | 1.3405 | 0.9553 | air |  |
| 3 | -8.9042 | 0.9083 | 1.93429 / 18.9 | element 2 |
| 4 | -6.2408 | 0.6337 | air |  |
| 5 | infinity | 0.8909 | 1.515 / 75 |  |
| 6 | infinity | 0.0668 | air | stop |
| 7 | infinity | 0.2178 | air |  |
| 8 | 8.3852 | 1.5546 | 1.88815 / 40.76 | element 3 |
| 9 | -3.1907 | 0.2108 | air |  |
| 10 | 4.2329 | 1.5549 | 1.69979 / 55.53 | element 4 |
| 11 | -1.6823 | 0.5571 | 1.93429 / 18.9 | element 5 |
| 12 | -10.8415 | 0.5477 | air |  |
| 13 | infinity | 1.0022 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0223 | 1.515 / 64 |  |
| 15 | infinity | 0.7795 | 1.507 / 63.26 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.038 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 65.9 deg | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

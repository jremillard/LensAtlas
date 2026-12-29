# Zoom lens, 9 elements, 1.015 to 1.184 mm, f/3.73 to 4.04

- lens: US10996455B2/example-2
- source: US10996455B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.015 to 1.184
- f_number: 3.73 to 4.04
- half_field_deg: 79.15
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system, image pickup
apparatus, and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1.015
to 1.184 mm at f/3.73 to 4.04, with a half field of 79.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d9 | d10 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.015 | 3.725 | 79.15 | 26.2 | 0.5128 | 0.1868 | 0.3714 | 0.6258 |
| 2 | 1.184 | 4.042 | not given | 5.25 | 0.1576 | 0.542 | 0.6516 | 0.3456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.383 | 1.88815 / 40.76 | element 1 |
| 2 | 1.3878 | 1.099 | air |  |
| 3 | infinity | 0.638 | 1.49557 / 75 |  |
| 4 | infinity | 0.6 | air |  |
| 5 | -6.5257 | 1.542 | 1.77621 / 49.6 | element 2 |
| 6 | -2.003 | 0.45 | 1.59911 / 39.24 | element 3 |
| 7 | -5.8083 | d7 | air |  |
| 8 | 3.3916 | 0.718 | 1.59667 / 35.31 | element 4 |
| 9 | -8.4609 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -7.1747 | 0.44 | 1.70442 / 30.13 | element 5 |
| 12 | 2.3594 | 0.473 | 1.48915 / 70.23 | element 6 |
| 13 | 4.8045 | d13 | air |  |
| 14 | 4.8345 | 0.718 | 1.77621 / 49.6 | element 7 |
| 15 | -7.9744 | 0.032 | air |  |
| 16 | 5.5772 | 1.358 | 1.69979 / 55.53 | element 8 |
| 17 | -2.4477 | 0.478 | 1.93429 / 18.9 | element 9 |
| 18 | -6.2241 | 0.964 | air |  |
| 19 | infinity | 1.45 | 1.51825 / 64.14 |  |
| 20 | infinity | 0.56 | 1.51825 / 64.14 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.015 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 79.15 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.184 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces, object distance.
- Field: the patent prints this height for every position, and the full angle for the distant object
  only.

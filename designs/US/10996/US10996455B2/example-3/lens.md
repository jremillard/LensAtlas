# Zoom lens, 10 elements, 1.049 to 1.334 mm, f/3.62 to 3.96

- lens: US10996455B2/example-3
- source: US10996455B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.049 to 1.334
- f_number: 3.62 to 3.96
- half_field_deg: 80.1
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system, image pickup
apparatus, and endoscope". It has 10 elements with spherical surfaces only. The focal length is
1.049 to 1.334 mm at f/3.62 to 3.96, with a half field of 80.1 degrees. The table gives 2 positions.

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
| 1 | 1.049 | 3.615 | 80.1 | 26.35 | 0.9606 | 0.1884 | 0.3962 | 0.6377 |
| 2 | 1.334 | 3.956 | not given | 2.55 | 0.0697 | 1.0793 | 0.7026 | 0.3313 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.383 | 1.88815 / 40.76 | element 1 |
| 2 | 1.317 | 1.176 | air |  |
| 3 | -7.4132 | 0.797 | 1.51825 / 64.14 | element 2 |
| 4 | -2.3089 | 0.374 | air |  |
| 5 | -1.9522 | 0.542 | 1.72733 / 29.23 | element 3 |
| 6 | 11.8496 | 0.723 | 1.77621 / 49.6 | element 4 |
| 7 | -2.5443 | d7 | air |  |
| 8 | 2.981 | 0.718 | 1.59667 / 35.31 | element 5 |
| 9 | -24.2805 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -5.8402 | 0.44 | 1.70442 / 30.13 | element 6 |
| 12 | 25.1198 | 0.4585 | 1.48915 / 70.23 | element 7 |
| 13 | 2.9224 | d13 | air |  |
| 14 | 3.8937 | 0.766 | 1.77621 / 49.6 | element 8 |
| 15 | -17.1962 | 0.032 | air |  |
| 16 | 2.6593 | 1.358 | 1.69979 / 55.53 | element 9 |
| 17 | -2.7452 | 0.4785 | 1.97189 / 17.47 | element 10 |
| 18 | 88.9617 | 0.382 | air |  |
| 19 | infinity | 0.45 | 1.51825 / 64.14 |  |
| 20 | infinity | 0.6586 | air |  |
| 21 | infinity | 0.55 | 1.56606 / 60.67 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.049 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 80.1 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 1.334 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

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

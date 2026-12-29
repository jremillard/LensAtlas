# Zoom lens, 9 elements, 1.038 to 1.339 mm, f/3.64 to 4

- lens: US10996455B2/example-5
- source: US10996455B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.038 to 1.339
- f_number: 3.64 to 4
- half_field_deg: 76.4
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system, image pickup
apparatus, and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1.038
to 1.339 mm at f/3.64 to 4, with a half field of 76.4 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d7 | d9 | d10 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.038 | 3.643 | 76.4 | 28.5 | 0.9783 | 0.2371 | 0.41 | 0.6329 |
| 2 | 1.339 | 4.002 | not given | 2.65 | 0.1185 | 1.0969 | 0.6936 | 0.3493 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.383 | 1.88815 / 40.76 | element 1 |
| 2 | 1.3455 | 1.162 | air |  |
| 3 | -5.3608 | 0.797 | 1.51825 / 64.14 | element 2 |
| 4 | -2.5651 | 0.375 | air |  |
| 5 | -2.1661 | 0.542 | 1.72733 / 29.23 | element 3 |
| 6 | 3.6031 | 0.871 | 1.77621 / 49.6 | element 4 |
| 7 | -2.6936 | d7 | air |  |
| 8 | 2.9415 | 0.718 | 1.59667 / 35.31 | element 5 |
| 9 | -27.8209 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -2.8799 | 0.901 | 1.48915 / 70.23 | element 6 |
| 12 | 2.9507 | d12 | air |  |
| 13 | 3.5161 | 0.766 | 1.77621 / 49.6 | element 7 |
| 14 | -10.2894 | 0.031 | air |  |
| 15 | 3.4931 | 1.447 | 1.69979 / 55.53 | element 8 |
| 16 | -2.0392 | 0.478 | 1.97189 / 17.47 | element 9 |
| 17 | -13.4569 | 0.082 | air |  |
| 18 | infinity | 0.45 | 1.51825 / 64.14 |  |
| 19 | infinity | 0.48 | air |  |
| 20 | infinity | 1 | 1.51825 / 64.14 |  |
| 21 | infinity | 0.55 | 1.56606 / 60.67 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.038 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 76.4 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.339 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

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

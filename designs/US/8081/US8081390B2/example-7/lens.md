# Zoom lens, 16 elements, 82.4 to 388.2 mm, f/4.6 to 5.8

- lens: US8081390B2/example-7
- source: US8081390B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 388.2
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 16 elements with spherical surfaces only. The focal
length is 82.4 to 388.2 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | not given | 4.7 | 20.1 | 10.67 | 49.33 | 29.01 | 42.308839 |
| 2 | 200 | 5.4 | not given | 46.24 | 12.05 | 18.72 | 36.64 | 17.69 | 66.32236 |
| 3 | 388.2 | 5.8 | not given | 65.78 | 2.1 | 28.66 | 40.26 | 3.74 | 76.677391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.0261 | 3.6 | 1.79504 / 28.7 | element 1 |
| 2 | 108.061 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -289.7806 | 0.2 | air |  |
| 4 | 89.095 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 500.5026 | d5 | air |  |
| 6 | -391.4927 | 1.8 | 1.83481 / 42.7 | element 4 |
| 7 | 85.9119 | 4 | air |  |
| 8 | -125.7195 | 1.7 | 1.72916 / 54.7 | element 5 |
| 9 | 48.2861 | 5 | 1.7847 / 26.3 | element 6 |
| 10 | -158.0961 | 5.2 | air |  |
| 11 | -75.2204 | 2 | 1.734 / 51.5 | element 7 |
| 12 | 149.3048 | d12 | air |  |
| 13 | 70.071 | 5.5 | 1.60311 / 60.7 | element 8 |
| 14 | 4661.8783 | 0.2 | air |  |
| 15 | 145.0522 | 5.2 | 1.49782 / 82.6 | element 9 |
| 16 | -54.0568 | 2 | 1.80809 / 22.8 | element 10 |
| 17 | -69.0322 | 1.6 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -36.9445 | 2.5 | 1.48749 / 70.5 | element 11 |
| 20 | -64.3707 | d20 | air |  |
| 21 | 178.9643 | 2.9 | 1.48749 / 70.5 | element 12 |
| 22 | -80.2954 | 0.2 | air |  |
| 23 | 57.3464 | 5.1 | 1.48749 / 70.5 | element 13 |
| 24 | -49.2038 | 1.5 | 1.80518 / 25.4 | element 14 |
| 25 | -129.8402 | d25 | air |  |
| 26 | -200.1086 | 4 | 1.80518 / 25.4 | element 15 |
| 27 | -30.0256 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 54.313 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.31 | mm | 0.169 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.32 | mm | 0.265 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 388.2 | mm | 1.55 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.66 | mm | 0.307 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.

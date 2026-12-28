# Telephoto lens, 12 elements, 133.33 mm, f/2.06

- lens: US10754169B2/embodiment-1
- source: US10754169B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 133.33
- f_number: 2.06
- half_field_deg: 9.22
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 12 elements with spherical surfaces only. The focal length is
133.33 mm at f/2.06, with a half field of 9.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.363 | 7.8 | 1.48749 / 70.2 | element 1 |
| 2 | 449.97 | 0.15 | air |  |
| 3 | 52.309 | 11.1 | 1.497 / 81.5 | element 2 |
| 4 | 469.993 | 0.15 | air |  |
| 5 | 54.389 | 4.78 | 1.91082 / 35.3 | element 3 |
| 6 | 84.133 | 5.53 | air |  |
| 7 | 257.056 | 2.4 | 1.738 / 32.3 | element 4 |
| 8 | 30.548 | 28.16 | air |  |
| 9 | 84.995 | 1.2 | 1.673 / 38.1 | element 5 |
| 10 | 25.353 | 6.98 | 1.76385 / 48.5 | element 6 |
| 11 | 263.626 | 2.5 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 158.284 | 1 | 1.6935 / 53.2 | element 7 |
| 14 | 39.128 | 4.29 | air |  |
| 15 | -58.093 | 4.89 | 1.80809 / 22.8 | element 8 |
| 16 | -22.336 | 1 | 1.72047 / 34.7 | element 9 |
| 17 | 274.565 | 8.42 | air |  |
| 18 | 144.993 | 7.23 | 1.58913 / 61.1 | element 10 |
| 19 | -35.084 | 1.2 | 1.80518 / 25.4 | element 11 |
| 20 | -57.695 | 0.54 | air |  |
| 21 | 99.907 | 4.21 | 1.804 / 46.6 | element 12 |
| 22 | -1041.667 | 54 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.33 | mm | 0.533 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.22 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

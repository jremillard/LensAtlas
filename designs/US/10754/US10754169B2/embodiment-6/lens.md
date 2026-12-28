# Telephoto lens, 13 elements, 133.33 mm, f/2.06

- lens: US10754169B2/embodiment-6
- source: US10754169B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 13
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
apparatus including the same". It has 13 elements with spherical surfaces only. The focal length is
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
| 1 | 141.813 | 4.48 | 1.48749 / 70.2 | element 1 |
| 2 | 491.458 | 0.15 | air |  |
| 3 | 56.484 | 10.55 | 1.497 / 81.5 | element 2 |
| 4 | 381.471 | 0.15 | air |  |
| 5 | 54.999 | 5.71 | 1.91082 / 35.3 | element 3 |
| 6 | 96.809 | 5.85 | air |  |
| 7 | 190.264 | 2.4 | 1.738 / 32.3 | element 4 |
| 8 | 33.171 | 30.83 | air |  |
| 9 | 102.541 | 1.2 | 1.62588 / 35.7 | element 5 |
| 10 | 31.268 | 6.83 | 1.7725 / 49.6 | element 6 |
| 11 | 269.228 | 3.57 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 65.441 | 3.43 | 1.883 / 40.8 | element 7 |
| 14 | 246.305 | 2 | air |  |
| 15 | 168.998 | 1 | 1.883 / 40.8 | element 8 |
| 16 | 32.232 | 5.22 | air |  |
| 17 | -40.462 | 5.07 | 1.80809 / 22.8 | element 9 |
| 18 | -18.896 | 1 | 1.72047 / 34.7 | element 10 |
| 19 | 114.908 | 2.46 | air |  |
| 20 | 83.409 | 9.28 | 1.60311 / 60.6 | element 11 |
| 21 | -24.529 | 1.2 | 1.84666 / 23.8 | element 12 |
| 22 | -40.723 | 0.15 | air |  |
| 23 | 104.186 | 4.12 | 1.84666 / 23.9 | element 13 |
| 24 | -900.15 | 53.95 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.33 | mm | 0.533 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 53.95 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.22 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

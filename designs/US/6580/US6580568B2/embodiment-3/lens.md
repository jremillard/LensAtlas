# Telephoto lens, 7 elements, 292.38 mm, f/5.7

- lens: US6580568B2/embodiment-3
- source: US6580568B2
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.38
- f_number: 5.7
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telephoto lens system". It has 7 elements
with spherical surfaces only. The focal length is 292.38 mm at f/5.7, with a half field of 6.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.78 | 8.05 | 1.48749 / 70.2 | element 1 |
| 2 | -254.587 | 0.5 | air |  |
| 3 | 71.7 | 7.9 | 1.497 / 81.6 | element 2 |
| 4 | -5402.519 | 1.08 | air |  |
| 5 | -330 | 3.1 | 1.66998 / 39.3 | element 3 |
| 6 | 93.5 | 28.49 | air |  |
| 7 | 2009.993 | 2.6 | 1.65412 / 39.7 | element 4 |
| 8 | 56.177 | 8.63 | air |  |
| 9 | 66.838 | 3.8 | 1.80518 / 25.4 | element 5 |
| 10 | 120.6 | 24.96 | air |  |
| 11 | infinity | 1.5 | air | stop in the patent, stop |
| 12 | 2264.952 | 4.4 | 1.61772 / 49.8 | 11 in the patent, element 6 |
| 13 | -82.5 | 37.02 | air | 12 in the patent |
| 14 | -60.633 | 2.3 | 1.83481 / 42.7 | 13 in the patent, element 7 |
| 15 | -148 | 117.648853 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.38 | mm | 1.17 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 117.64 | mm | 0.471 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

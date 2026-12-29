# Telephoto lens, 17 elements, 132 mm, f/4.6

- lens: US4952039A/lens-table-1
- source: US4952039A
- example: Lens table 1, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 132
- f_number: 4.6
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro-adapted zoom lens
system capable of high zoom ratio while covering wide angles". It has 17 elements with spherical
surfaces only. The focal length is 132 mm at f/4.6, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 603.179 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 56.533 | 5.99 | air |  |
| 3 | 125.548 | 5.18 | 1.58913 / 61 | element 2 |
| 4 | -293.229 | 0.1 | air |  |
| 5 | 55.238 | 6.97 | 1.7725 / 49.7 | element 3 |
| 6 | -371.69 | 36.78 | air |  |
| 7 | 148.723 | 1.6 | 1.83481 / 42.7 | element 4 |
| 8 | 21.693 | 4.64 | air |  |
| 9 | -50.9 | 1.5 | 1.713 / 53.8 | element 5 |
| 10 | 20.659 | 5.79 | 1.80518 / 25.4 | element 6 |
| 11 | -52.173 | 0.15 | air |  |
| 12 | -51.078 | 1.5 | 1.83481 / 42.7 | element 7 |
| 13 | 193.337 | 3 | air |  |
| 14 | 52.475 | 4.59 | 1.64769 / 33.8 | element 8 |
| 15 | -46.239 | 1.15 | air |  |
| 16 | -27.162 | 1.7 | 1.84666 / 23.9 | element 9 |
| 17 | -169.834 | 0.1 | air |  |
| 18 | 43.266 | 2.7 | 1.6968 / 55.5 | element 10 |
| 19 | 117.995 | 1 | air |  |
| 20 | 57.079 | 3.34 | 1.7725 / 49.7 | element 11 |
| 21 | -709.565 | 0.1 | air |  |
| 22 | 37.173 | 8.5 | 1.6935 / 53.2 | element 12 |
| 23 | -38.382 | 2 | 1.71736 / 29.5 | element 13 |
| 24 | -1225.402 | 3.92 | air |  |
| 25 | 232.987 | 1.7 | 1.834 / 37.2 | element 14 |
| 26 | 15.101 | 6.46 | 1.51454 / 54.7 | element 15 |
| 27 | -101.687 | 0.14 | air |  |
| 28 | 131 | 3.48 | 1.68893 / 31.1 | element 16 |
| 29 | -35.057 | 1.36 | air |  |
| 30 | -20.254 | 1.5 | 1.83481 / 42.7 | element 17 |
| 31 | -84.899 | 70.248902 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 132 | mm | 0.528 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 70.23 | mm | 0.281 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

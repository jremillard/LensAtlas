# Camera lens, 19 elements, 9.65 mm, f/1.6

- lens: US4591244A/embodiment-4
- source: US4591244A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.65
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 9.65 mm at f/1.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1502.13023 | 2.3 | 1.80518 / 25.36 | element 1 |
| 2 | 90.78012 | 5.8 | air |  |
| 3 | 1926.73228 | 4.3 | 1.49782 / 82.28 | element 2 |
| 4 | -183.73229 | 0.2 | air |  |
| 5 | 109.90946 | 7.6 | 1.60311 / 60.68 | element 3 |
| 6 | -255.50723 | 0.2 | air |  |
| 7 | 58.97339 | 9 | 1.60311 / 60.68 | element 4 |
| 8 | 888.25417 | 0.77634 | air |  |
| 9 | 52.54722 | 1 | 1.77279 / 49.44 | element 5 |
| 10 | 16.69305 | 4.4 | air |  |
| 11 | -94.40983 | 1.3 | 1.77279 / 49.44 | element 6 |
| 12 | 270.28738 | 3.3 | air |  |
| 13 | -18.84218 | 1 | 1.713 / 53.97 | element 7 |
| 14 | 29.89061 | 3.7 | 1.80518 / 25.36 | element 8 |
| 15 | -54.55838 | 52.58988 | air |  |
| 16 | -27.12786 | 1 | 1.77279 / 49.44 | element 9 |
| 17 | 48.81202 | 3.5 | 1.7847 / 26.07 | element 10 |
| 18 | -182.34763 | 4.01614 | air |  |
| 19 | -84.05917 | 4.4 | 1.5168 / 64.12 | element 11 |
| 20 | -28.13976 | 0.2 | air |  |
| 21 | 191.32051 | 11 | 1.49782 / 82.28 | element 12 |
| 22 | -23.89707 | 1 | 1.7495 / 35.19 | element 13 |
| 23 | -60.76258 | 0.2 | air |  |
| 24 | 94.96796 | 5.5 | 1.48749 / 70.24 | element 14 |
| 25 | -80.33178 | 0.2 | air |  |
| 26 | 36.35731 | 6.5 | 1.48749 / 70.24 | element 15 |
| 27 | 647.60464 | 25.4564 | air |  |
| 28 | -4355.69598 | 1.2 | 1.75692 / 31.7 | element 16 |
| 29 | 20.13725 | 5.01602 | air |  |
| 30 | 23.41871 | 6 | 1.50137 / 56.46 | element 17 |
| 31 | -39.05657 | 0.2 | air |  |
| 32 | 44.0663 | 5.8 | 1.50137 / 56.46 | element 18 |
| 33 | -20.99092 | 1 | 1.79631 / 40.98 | element 19 |
| 34 | -92.42991 | 22.934132 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.65 | mm | 0.0386 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 22.93 | mm | 0.0917 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 15, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

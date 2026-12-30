# Camera lens, 6 elements, 250 mm

- lens: US4189214A/table-1
- source: US4189214A
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 250
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Fourier transform lens system". It has 6
elements with spherical surfaces only. The focal length is 250 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.02575 | 13.06824 | 1.64126 | element 1 |
| 2 | -143.39065 | 8.57622 | 1.75106 | element 2 |
| 3 | 175.1994 | 62.26196 | air |  |
| 4 | 37.7086 | 5.42395 | 1.49799 | element 3 |
| 5 | 31.05629 | 27.63379 | air |  |
| 6 | -31.68006 | 2.24995 | 1.53889 | element 4 |
| 7 | -61.11344 | 39.89184 | air |  |
| 8 | -107.10047 | 10.25952 | 1.78177 | element 5 |
| 9 | -64.59962 | 7.24256 | air |  |
| 10 | -207.07091 | 3.17446 | 1.77564 | element 6 |
| 11 | -110.18753 | 88.496667 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 250 | mm | 1 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- It is a Fourier transform lens. The object, 50 mm in diameter, lies in the front focal plane, and
  its spectrum is formed in the back focal plane, where the aperture is.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

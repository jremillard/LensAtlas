# Telephoto lens, 9 elements, 1 mm, f/3.2

- lens: US6600609B2/table-5
- source: US6600609B2
- example: Table 5 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.2
- half_field_deg: 13.1
- wavelength_um: 0.5461
- reading: AI

## Description

A telephoto lens by Fuji Photo Film Optical Co., Ltd. from the patent "Inner-focus-type lens". It
has 9 elements with spherical surfaces only. The focal length is 1 mm at f/3.2, with a half field of
13.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.41608 | 0.07088 | 1.77621 / 49.6 | element 1 |
| 2 | 2.84793 | 0.00133 | air |  |
| 3 | 0.30277 | 0.05333 | 1.49845 / 81.6 | element 2 |
| 4 | 0.85835 | 0.01148 | air |  |
| 5 | 1.77077 | 0.02 | 1.69416 / 31.2 | element 3 |
| 6 | 0.23239 | 0.02531 | air |  |
| 7 | 0.42436 | 0.03333 | 1.49845 / 81.6 | element 4 |
| 8 | 2.15612 | 0.03333 | air |  |
| 9 | -11.3975 | 0.012 | 1.6738 / 57.2 | element 5 |
| 10 | 0.16666 | 0.02667 | 1.83932 / 37.2 | element 6 |
| 11 | 0.27954 | 0.24069 | air |  |
| 12 | 0.77171 | 0.04 | 1.56433 / 45.3 | element 7 |
| 13 | -0.49975 | 0.03397 | air |  |
| 14 | -0.21751 | 0.01333 | 1.72538 / 34.7 | element 8 |
| 15 | -2.07488 | 0.00667 | air |  |
| 16 | -1.18462 | 0.06049 | 1.77621 / 49.6 | element 9 |
| 17 | -0.25516 | 0.5224907 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 in text.md |
| f1 | focal length | surfaces 1 to 8 | 0.697 | mm | 0.002 | printed | Table 5 in text.md |
| f2 | focal length | surfaces 9 to 11 | -0.493 | mm | 0.002 | printed | Table 5 in text.md |
| f3 | focal length | surfaces 12 to 17 | 0.673 | mm | 0.002 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands between surface 11 and surface 12. Its place is not printed.
- The lengths are for a focal length of 1. The patent names 200 mm for film of 6 x 8 cm.
- The lens focuses with the group of surfaces 9 to 11. The patent draws aberrations for an object at
  8.5 times the focal length, but does not print the spaces for it.
- The table was read by an AI from the text of the patent and traced before it was taken.

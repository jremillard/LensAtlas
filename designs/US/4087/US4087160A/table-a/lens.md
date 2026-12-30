# Zoom lens, 16 elements, 0.46 to 3.44 mm, f/1.2 to 1.5

- lens: US4087160A/table-a
- source: US4087160A
- example: Table A in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.46 to 3.44
- f_number: 1.2 to 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Camera objective of variable
focal length". It has 16 elements with spherical surfaces only. The focal length is 0.46 to 3.44 mm
at f/1.2 to 1.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.105 behind surface 20, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.235.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d12 | d14 | d30 |
|---|---|---|---|---|---|---|
| 1 | 0.46 | 1.2 | 0.061 | 1.54 | 0.416 | 0.7141325 |
| 2 | 1 | not given | 0.951 | 0.575 | 0.49 | 0.7139622 |
| 3 | 3.44 | 1.5 | 1.773 | 0.184 | 0.059 | 0.7072803 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.871 | 0.15 | 1.805 / 25.4 | element 1 |
| 2 | 3.172 | 0.46 | 1.607 / 59.5 | element 2 |
| 3 | -262.556 | 0.01 | air |  |
| 4 | 3.74 | 0.32 | 1.689 / 49.5 | element 3 |
| 5 | 30.344 | 0.01 | air |  |
| 6 | 3.047 | 0.29 | 1.744 / 44.8 | element 4 |
| 7 | 8.896 | d7 | air |  |
| 8 | 5.897 | 0.08 | 1.691 / 54.7 | element 5 |
| 9 | 1.02 | 0.39 | air |  |
| 10 | -1.317 | 0.15 | 1.847 / 23.8 | element 6 |
| 11 | -0.954 | 0.06 | 1.569 / 63.1 | element 7 |
| 12 | 6.8 | d12 | air |  |
| 13 | -1.018 | 0.06 | 1.744 / 44.8 | element 8 |
| 14 | -3.854 | d14 | air |  |
| 15 | 5.601 | 0.17 | 1.62 / 60.3 | element 9 |
| 16 | -2.361 | 0.01 | air |  |
| 17 | 3.879 | 0.14 | 1.62 / 60.3 | element 10 |
| 18 | -5.87 | 0.06 | air |  |
| 19 | infinity | 0.32 | 1.517 / 64.2 | element 11 |
| 20 | infinity | 0.21 | air |  |
| 21 | 1.752 | 0.18 | 1.62 / 60.3 | element 12 |
| 22 | -6.856 | 0.01 | air |  |
| 23 | 1.015 | 0.18 | 1.62 / 60.3 | element 13 |
| 24 | 2.066 | 0.25 | air |  |
| 25 | -1.059 | 0.14 | 1.847 / 23.8 | element 14 |
| 26 | 1.059 | 0.21 | air |  |
| 27 | infinity | 0.21 | 1.713 / 53.8 | element 15 |
| 28 | -0.772 | 0.01 | air |  |
| 29 | 0.953 | 0.14 | 1.62 / 60.3 | element 16 |
| 30 | 4.297 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.46 | mm | 0.036 | printed | Table A in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.036 | printed | Table A in text.md |
| f_3 | focal length | position 3 | 3.44 | mm | 0.036 | printed | Table A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image diagonal 0.47.
- Lengths are for a middle focal length of 1 and have two or three decimals, so the calculated focal
  lengths are up to 1 % off.
- The plate between the last fixed front lens and the diaphragm is a prism for the finder, given as
  a glass block.
- Stop: the text calls this space s_d; in the second example it is named the diaphragm space.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 12 elements, 0.589 to 1.624 mm, f/1.2

- lens: US4261648A/table-v
- source: US4261648A
- example: TABLE V in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.589 to 1.624
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vockenhuber; Karl from the patent "Pancratic objective". It has 12 elements with
spherical surfaces only. The focal length is 0.589 to 1.624 mm at f/1.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d13 | d24 |
|---|---|---|---|---|---|---|
| 1 | 0.589 | 1.2 | 0.056 | 1.141 | 0.644 | 0.6964242 |
| 2 | 1 | 1.2 | 0.66 | 0.828 | 0.353 | 0.6965511 |
| 3 | 1.624 | 1.2 | 1.018 | 0.269 | 0.554 | 0.696909 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.033 | 0.114 | 1.805 / 25.4 | element 1 |
| 2 | 2.143 | 0.158 | air |  |
| 3 | 2.796 | 0.315 | 1.603 / 60.6 | element 2 |
| 4 | -15.015 | 0.006 | air |  |
| 5 | 1.869 | 0.36 | 1.651 / 55.9 | element 3 |
| 6 | -77.656 | d6 | air |  |
| 7 | infinity | 0.063 | 1.713 / 53.8 | element 4 |
| 8 | 0.905 | 0.177 | air |  |
| 9 | -2.511 | 0.063 | 1.643 / 58 | element 5 |
| 10 | 0.972 | 0.164 | 1.847 / 23.8 | element 6 |
| 11 | 3.401 | d11 | air |  |
| 12 | 2.347 | 0.139 | 1.62 / 60.3 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.158 | air | stop |
| 15 | 1.135 | 0.151 | 1.62 / 60.3 | element 8 |
| 16 | -4.127 | 0.006 | air |  |
| 17 | 0.929 | 0.148 | 1.62 / 60.3 | element 9 |
| 18 | 1.421 | 0.208 | air |  |
| 19 | -1.024 | 0.237 | 1.847 / 23.8 | element 10 |
| 20 | 0.948 | 0.17 | air |  |
| 21 | 17.254 | 0.17 | 1.713 / 53.8 | element 11 |
| 22 | -0.726 | 0.006 | air |  |
| 23 | 0.831 | 0.117 | 1.67 / 47.1 | element 12 |
| 24 | 2.965 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.589 | mm | 0.00236 | printed | TABLE V in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | TABLE V in text.md |
| f_3 | focal length | position 3 | 1.624 | mm | 0.0065 | printed | TABLE V in text.md |
| f_II | focal length of the second group |  | -0.875 | mm | 0.003 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a middle focal length of 1.
- The space s6 is printed as a variable and a fixed part with the diaphragm between them.
- The table was read by an AI from the text of the patent and traced before it was taken.

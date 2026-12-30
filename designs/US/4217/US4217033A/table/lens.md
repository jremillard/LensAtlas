# Zoom lens, 15 elements, 0.666 to 2.863 mm, f/1.2 to 1.5

- lens: US4217033A/table
- source: US4217033A
- example: Table in paragraph 5 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.666 to 2.863
- f_number: 1.2 to 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vockenhuber; Karl from the patent "Camera objective of variable focal length". It has
15 elements with spherical surfaces only. The focal length is 0.666 to 2.863 mm at f/1.2 to 1.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d13 | d30 |
|---|---|---|---|---|---|---|
| 1 | 0.666 | 1.2 | 0.063 | 1.529 | 0.501 | 0.8709659 |
| 2 | 1 | not given | 0.635 | 0.929 | 0.529 | 0.8708475 |
| 3 | 2.863 | 1.5 | 1.635 | 0.278 | 0.18 | 0.8688493 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.626 | 0.139 | 1.805 / 25.4 | element 1 |
| 2 | 2.734 | 0.077 | air |  |
| 3 | 2.734 | 0.499 | 1.62 / 60.3 | element 2 |
| 4 | -21.705 | 0.008 | air |  |
| 5 | 2.806 | 0.233 | 1.667 / 48.4 | element 3 |
| 6 | 18.186 | d6 | air |  |
| 7 | 6.973 | 0.077 | 1.713 / 53.8 | element 4 |
| 8 | 1.143 | 0.317 | air |  |
| 9 | -1.817 | 0.077 | 1.62 / 60.3 | element 5 |
| 10 | 1.817 | 0.213 | 1.805 / 25.4 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -1.237 | 0.077 | 1.744 / 44.8 | element 7 |
| 13 | -4.629 | d13 | air |  |
| 14 | 6.802 | 0.213 | 1.62 / 60.3 | element 8 |
| 15 | -2.883 | 0.008 | air |  |
| 16 | 4.703 | 0.17 | 1.62 / 60.3 | element 9 |
| 17 | -7.12 | 0.077 | air |  |
| 18 | infinity | 0.387 | 1.517 / 64.2 | element 10 |
| 19 | infinity | 0.116 | air |  |
| 20 | infinity | 0.139 | air | stop |
| 21 | 2.294 | 0.224 | 1.62 / 60.3 | element 11 |
| 22 | -7.306 | 0.008 | air |  |
| 23 | 1.225 | 0.221 | 1.62 / 60.3 | element 12 |
| 24 | 2.66 | 0.31 | air |  |
| 25 | -1.29 | 0.166 | 1.847 / 23.8 | element 13 |
| 26 | 1.29 | 0.252 | air |  |
| 27 | -70.722 | 0.255 | 1.713 / 53.8 | element 14 |
| 28 | -0.947 | 0.008 | air |  |
| 29 | 1.137 | 0.174 | 1.62 / 60.3 | element 15 |
| 30 | 4.42 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.666 | mm | 0.00266 | printed | Table in paragraph 5 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table in paragraph 5 in text.md |
| f_3 | focal length | position 3 | 2.863 | mm | 0.0115 | printed | Table in paragraph 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 22 is printed as +1.290, but the text calls lens L12 biconcave. Used: -1.290. With the
  printed sign the focal lengths are 0.430, 0.653 and 1.977.
- Thickness d3 is printed as 0.333 (0.33 in the claim). Used: 0.233. No other change of one digit
  gives all three focal lengths: they become 0.666, 1.001 and 2.871 and the image stays in place
  within 0.002; with 0.333 they are 0.688, 1.044 and 3.130 and the image moves by 0.054.
- The stop is the iris diaphragm 7 between the prism and the rear group. Its place is printed: 0.116
  behind the prism.
- All lengths are in units of the middle focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 12 elements, 0.59 to 1.638 mm, f/1.2

- lens: US4261648A/table-iv
- source: US4261648A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.59 to 1.638
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vockenhuber; Karl from the patent "Pancratic objective". It has 12 elements with
spherical surfaces only. The focal length is 0.59 to 1.638 mm at f/1.2. The table gives 3 positions.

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
| 1 | 0.59 | 1.2 | 0.043 | 1.059 | 0.578 | 0.6910992 |
| 2 | 1 | 1.2 | 0.581 | 0.752 | 0.348 | 0.6911984 |
| 3 | 1.638 | 1.2 | 0.904 | 0.198 | 0.578 | 0.6916203 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.395 | 0.106 | 1.805 / 25.4 | element 1 |
| 2 | 1.949 | 0.143 | air |  |
| 3 | 2.542 | 0.304 | 1.603 / 60.6 | element 2 |
| 4 | -13.652 | 0.006 | air |  |
| 5 | 1.699 | 0.36 | 1.651 / 55.9 | element 3 |
| 6 | -70.246 | d6 | air |  |
| 7 | -31.045 | 0.059 | 1.713 / 53.8 | element 4 |
| 8 | 0.859 | 0.165 | air |  |
| 9 | -3.415 | 0.056 | 1.643 / 58 | element 5 |
| 10 | 0.897 | 0.149 | 1.847 / 23.8 | element 6 |
| 11 | 2.395 | d11 | air |  |
| 12 | 2.132 | 0.137 | 1.62 / 60.3 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.155 | air | stop |
| 15 | 1.447 | 0.186 | 1.62 / 60.3 | element 8 |
| 16 | -5.554 | 0.006 | air |  |
| 17 | 1.005 | 0.146 | 1.62 / 60.3 | element 9 |
| 18 | 2.528 | 0.205 | air |  |
| 19 | -1.277 | 0.233 | 1.847 / 23.8 | element 10 |
| 20 | 0.987 | 0.168 | air |  |
| 21 | 4.244 | 0.174 | 1.713 / 53.8 | element 11 |
| 22 | -0.852 | 0.006 | air |  |
| 23 | 0.83 | 0.124 | 1.67 / 47.1 | element 12 |
| 24 | 2.485 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.59 | mm | 0.00236 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 1.638 | mm | 0.00655 | printed | TABLE IV in text.md |
| f_II | focal length of the second group |  | -0.807 | mm | 0.003 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a middle focal length of 1.
- The space s6 is printed as a variable and a fixed part with the diaphragm between them.
- The radius of surface 8 is printed as 0.829. Used here: 0.859. With it all three focal lengths fit
  within 0.1 %, the image stays in place, and the second group has the printed focal length 0.807.
  With 0.829 the focal lengths are 2.6 % off and the image moves.
- The table was read by an AI from the text of the patent and traced before it was taken.

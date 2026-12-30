# Zoom lens, 10 elements, 76.5 to 192 mm, f/4

- lens: US4304466A/table-iii
- source: US4304466A
- example: TABLE III in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 192
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 76.5 to 192 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d19 |
|---|---|---|---|---|
| 1 | 76.5 | 4 | 44.107 | 37.01416 |
| 2 | 129.2 | 4 | 15.649 | 67.11507 |
| 3 | 192 | 4 | 2.1 | 103.6945 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -88.1 | 2.5 | 1.642 / 59.9 | element 1 |
| 2 | 67.104 | 0.19 | air |  |
| 3 | 64.014 | 4.5 | 1.812 / 25.2 | element 2 |
| 4 | 136.313 | d4 | air |  |
| 5 | 134.983 | 6.5 | 1.609 / 56.4 | element 3 |
| 6 | -159.956 | 0.15 | air |  |
| 7 | 58.708 | 12.5 | 1.489 / 70.2 | element 4 |
| 8 | -98.315 | 2 | 1.812 / 25.2 | element 5 |
| 9 | 573.019 | 0.15 | air |  |
| 10 | 28.413 | 15.4 | 1.489 / 70.2 | element 6 |
| 11 | 335.947 | 3.2 | 1.646 / 47.6 | element 7 |
| 12 | 25.535 | 2.95 | air |  |
| 13 | 35.799 | 5.74 | 1.489 / 70.2 | element 8 |
| 14 | 110.481 | 6.02 | air |  |
| 15 | infinity | 15.8 | air | stop |
| 16 | -20.282 | 2.33 | 1.605 / 60.4 | element 9 |
| 17 | -40.78 | 0.2 | air |  |
| 18 | 142.976 | 3.76 | 1.791 / 25.4 | element 10 |
| 19 | -296.675 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 2.45 | printed | TABLE III in text.md |
| f_2 | focal length | position 2 | 129.2 | mm | 4.13 | printed | TABLE III in text.md |
| f_3 | focal length | position 3 | 192 | mm | 6.14 | printed | TABLE III in text.md |
| f_front | focal length of the first group |  | -97.99 | mm | 0.5 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 1.1 to 2.8 % longer than printed. The two groups have their
  printed focal lengths within 0.1 %, so the lens data are right and the printed values are rounded
  or belong to slightly other spaces.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 12 elements, 0.591 to 1.632 mm, f/1.3

- lens: US4261648A/table-i
- source: US4261648A
- example: TABLE I in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.591 to 1.632
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vockenhuber; Karl from the patent "Pancratic objective". It has 12 elements with
spherical surfaces only. The focal length is 0.591 to 1.632 mm at f/1.3. The table gives 3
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
| 1 | 0.591 | 1.3 | 0.05 | 1.031 | 0.581 | 0.6833451 |
| 2 | 1 | 1.3 | 0.588 | 0.725 | 0.348 | 0.6836148 |
| 3 | 1.632 | 1.3 | 0.911 | 0.179 | 0.572 | 0.6839077 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.386 | 0.106 | 1.805 / 25.4 | element 1 |
| 2 | 1.994 | 0.143 | air |  |
| 3 | 2.704 | 0.305 | 1.603 / 60.6 | element 2 |
| 4 | -13.757 | 0.006 | air |  |
| 5 | 1.724 | 0.373 | 1.658 / 50.9 | element 3 |
| 6 | -42.46 | d6 | air |  |
| 7 | -72.759 | 0.059 | 1.713 / 53.8 | element 4 |
| 8 | 0.821 | 0.165 | air |  |
| 9 | -2.395 | 0.056 | 1.589 / 61.3 | element 5 |
| 10 | 0.914 | 0.149 | 1.805 / 25.4 | element 6 |
| 11 | 2.836 | d11 | air |  |
| 12 | 2.091 | 0.137 | 1.517 / 64.2 | element 7 |
| 13 | -11.609 | d13 | air |  |
| 14 | infinity | 0.28 | air | stop |
| 15 | 1.027 | 0.211 | 1.62 / 60.3 | element 8 |
| 16 | -10.449 | 0.006 | air |  |
| 17 | 0.812 | 0.137 | 1.624 / 47 | element 9 |
| 18 | 1.684 | 0.137 | air |  |
| 19 | -1.534 | 0.14 | 1.847 / 28.8 | element 10 |
| 20 | 0.773 | 0.211 | air |  |
| 21 | -56.811 | 0.165 | 1.713 / 53.8 | element 11 |
| 22 | -0.786 | 0.006 | air |  |
| 23 | 0.855 | 0.118 | 1.717 / 48 | element 12 |
| 24 | 2.356 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.591 | mm | 0.00236 | printed | TABLE I in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | TABLE I in text.md |
| f_3 | focal length | position 3 | 1.632 | mm | 0.00653 | printed | TABLE I in text.md |
| f_II | focal length of the second group |  | -0.808 | mm | 0.003 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a middle focal length of 1.
- The space s6 is printed as a variable and a fixed part with the diaphragm between them.
- Lens 12 has the thickness 0.118. The table calls it d11 a second time.
- The table was read by an AI from the text of the patent and traced before it was taken.

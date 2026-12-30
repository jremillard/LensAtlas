# Zoom lens, 12 elements, 50 to 135 mm, f/4.5

- lens: US4449791A/embodiment-1
- source: US4449791A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 135
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Three-group zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 50 to 135 mm at f/4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d13 | d23 |
|---|---|---|---|---|---|
| 1 | 50 | 4.5 | 2.495 | 35.69 | 66.409 |
| 2 | 95.46 | 4.5 | 24.064 | 13.347 | 76.818 |
| 3 | 135 | 4.5 | 33.615 | 0.535 | 81.427 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 533.59 | 1.5 | 1.8052 / 25.4 | element 1 |
| 2 | 84.07 | 6 | 1.67 / 47.1 | element 2 |
| 3 | -377.89 | 0.1 | air |  |
| 4 | 64.57 | 5 | 1.717 / 48.1 | element 3 |
| 5 | 196.59 | d5 | air |  |
| 6 | 119.01 | 1.1 | 1.744 / 45.1 | element 4 |
| 7 | 26.94 | 7.15 | air |  |
| 8 | -108.42 | 3.1 | 1.7234 / 38 | element 5 |
| 9 | -35.11 | 1.5 | air |  |
| 10 | -29.88 | 1.15 | 1.713 / 54 | element 6 |
| 11 | 50.31 | 1.35 | air |  |
| 12 | 42.32 | 3 | 1.795 / 28.6 | element 7 |
| 13 | 498.92 | d13 | air |  |
| 14 | 59.35 | 2.3 | 1.5891 / 61.2 | element 8 |
| 15 | -2202 | 0.2 | air |  |
| 16 | 29.18 | 3.45 | 1.5112 / 50.9 | element 9 |
| 17 | 68.09 | 0.2 | air |  |
| 18 | 24.17 | 3.8 | 1.5168 / 64.1 | element 10 |
| 19 | 39.33 | 5.4 | air |  |
| 20 | 173.54 | 1.85 | 1.8052 / 25.4 | element 11 |
| 21 | 19.91 | 6 | air |  |
| 22 | 44.01 | 4.1 | 1.6127 / 44.4 | element 12 |
| 23 | -62.2 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 66.409 | mm | 0.3 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 95.46 | mm | 0.382 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 76.818 | mm | 0.57276 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 81.427 | mm | 0.81 | printed | First Embodiment in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 108 | mm | 0.15 | printed | First Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 13 |  | -35.5 | mm | 0.15 | printed | First Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 14 to 23 |  | 48.5 | mm | 0.15 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the third element is printed as 1.1. Used here: 1.717, the glass with the printed
  Abbe number 48.1 (the third embodiment prints it). With it the focal length of the first group is
  108.00 as printed.
- The radius of surface 17 is printed as 24.17, the same number as surface 18. Used here: 68.09,
  calculated from the printed focal length 48.5 of the third group. With this one number the focal
  lengths and the image distances fit at all three positions within 0.02.
- The table was read by an AI from the text of the patent and traced before it was taken.

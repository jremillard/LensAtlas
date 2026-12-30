# Zoom lens, 10 elements, 50 to 192 mm, f/4

- lens: US4304466A/table-ii
- source: US4304466A
- example: TABLE II in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 50 to 192
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 50 to 192 mm at f/4. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d14 | d18 |
|---|---|---|---|---|---|
| 1 | 50 | 4 | 67.831 | 22.834 | 19.14724 |
| 2 | 75 | 4 | 39.358 | 21.846 | 34.59324 |
| 3 | 135 | 4 | 12.593 | 22.208 | 69.54146 |
| 4 | 192 | 4 | 2.696 | 22.925 | 102.0259 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -81.235 | 2.5 | 1.729 / 53.4 | element 1 |
| 2 | 64.727 | 0.19 | air |  |
| 3 | 64.688 | 4.5 | 1.813 / 25.3 | element 2 |
| 4 | 230.458 | d4 | air |  |
| 5 | 116.205 | 6.5 | 1.56 / 61.4 | element 3 |
| 6 | -118.23 | 0.15 | air |  |
| 7 | 59.886 | 12.5 | 1.489 / 70.2 | element 4 |
| 8 | -96.191 | 2 | 1.813 / 25.3 | element 5 |
| 9 | 557.537 | 0.15 | air |  |
| 10 | 28.53 | 15.4 | 1.489 / 70.2 | element 6 |
| 11 | 410.187 | 3.2 | 1.633 / 48.6 | element 7 |
| 12 | 25.976 | 2.95 | air |  |
| 13 | 37.52 | 5.74 | 1.489 / 70.2 | element 8 |
| 14 | 105.944 | d14 | air |  |
| 15 | -19.584 | 2.33 | 1.614 / 59.5 | element 9 |
| 16 | -40.587 | 0.2 | air |  |
| 17 | 103.944 | 3.76 | 1.792 / 25.5 | element 10 |
| 18 | -781.97 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 1.6 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 75 | mm | 2.4 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 135 | mm | 4.32 | printed | TABLE II in text.md |
| f_4 | focal length | position 4 | 192 | mm | 6.14 | printed | TABLE II in text.md |
| f_front | focal length of the first group |  | -88.63 | mm | 0.5 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 1 to 3 % longer than printed. The two groups have their printed
  focal lengths within 0.3 %.
- The text names two diaphragms, one just before surface 5 and one between surfaces 14 and 15. At
  the longer focal lengths the second one limits the aperture. Their distances are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

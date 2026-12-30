# Zoom projection lens, 11 elements, 16 to 25.6 mm, f/2.64 to 3.44

- lens: US8139293B2/example-2
- source: US8139293B2
- example: Example 2 (Table 2) in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16 to 25.6
- f_number: 2.64 to 3.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Premier Image Technology for a projector. The rows run from the screen
side to the display. It has 11 elements with spherical surfaces only. The focal length is 16 to 25.6
mm at f/2.64 to 3.44. The last block of glass stands for the prism and the cover glass of the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 16 | 1700 | 2.64 | 19.72572 | 25 | 0.07621239 |
| 2 | 25.6 | 1700 | 3.44 | 2.04975 | 34.12 | 0.1332151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.89034 | 4.530306 | 1.496999 / 81.54589 | element 1 |
| 2 | -39472.72 | 0.15 | air |  |
| 3 | 32.36923 | 1.6 | 1.650996 / 56.16372 | element 2 |
| 4 | 17.38249 | 7.301365 | air |  |
| 5 | 347.6979 | 1.45 | 1.882997 / 40.76511 | element 3 |
| 6 | 21.92383 | 10.79018 | air |  |
| 7 | 28.31657 | 1.993376 | 1.92286 / 18.89691 | element 4 |
| 8 | 39.11825 | d8 | air |  |
| 9 | 83.46944 | 1.986532 | 1.785896 / 44.20264 | element 5 |
| 10 | -98.26083 | 0.15 | air |  |
| 11 | 27.91382 | 2.535763 | 1.834807 / 42.71367 | element 6 |
| 12 | 489.0707 | 2.097901 | air |  |
| 13 | -55.78423 | 5.591877 | 1.84666 / 23.77794 | element 7 |
| 14 | infinity | 4.89528 | air |  |
| 15 | -206.7472 | 1.45 | 1.756998 / 47.82317 | stop |
| 16 | -34.31424 | 2.04218 | 1.784723 / 25.68345 | element 9 |
| 17 | 23.89549 | 0.888141 | air |  |
| 18 | 320.1188 | 1.45 | 1.756998 / 47.82317 | element 10 |
| 19 | -45.56951 | 0.15 | air |  |
| 20 | 49.49416 | 2.061378 | 1.693495 / 50.81065 | element 11 |
| 21 | -37.53172 | d21 | air |  |
| 22 | infinity | 1.05 | 1.5068 / 63.35 | glass block or cover glass |
| 23 | infinity | 1.11 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | Example 2 (Table 2) in text.md |
| f_2 | focal length | position 2 | 25.6 | mm | 0.102 | printed | Example 2 (Table 2) in text.md |
| f_1_8 | focal length of surfaces 1 to 8 alone | position 1 | -28.43 | mm | 0.114 | printed | Example 2 in text.md |
| f_9_21 | focal length of surfaces 9 to 21 alone | position 1 | 26.53 | mm | 0.106 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is an opaque layer on the front face of the eighth lens, surface 15.
- The table was read by an AI from the text of the patent and traced before it was taken.

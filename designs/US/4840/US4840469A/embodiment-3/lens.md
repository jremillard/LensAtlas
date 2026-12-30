# Zoom lens, 12 elements, 71.5 to 205.006 mm, f/4.1 to 5.5

- lens: US4840469A/embodiment-3
- source: US4840469A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 205.006
- f_number: 4.1 to 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 71.5 to 205.006 mm at f/4.1 to 5.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d21 |
|---|---|---|---|---|---|
| 1 | 71.5 | 4.1 | 1.741 | 16.985 | 40.922 |
| 2 | 135 | not given | 28.503 | 7.923 | 51.636 |
| 3 | 205.006 | 5.5 | 36.546 | 1.065 | 68.755 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.745 | 3.7 | 1.5168 / 64.1 | element 1 |
| 2 | 4325.365 | 0.1 | air |  |
| 3 | 87.61 | 2 | 1.80458 / 25.5 | element 2 |
| 4 | 52.453 | 7.7 | 1.5168 / 64.1 | element 3 |
| 5 | -416.542 | d5 | air |  |
| 6 | -150.751 | 1.2 | 1.6516 / 58.5 | element 4 |
| 7 | 20.543 | 3.4 | 1.86074 / 23 | element 5 |
| 8 | 36.37 | 4.2 | air |  |
| 9 | -35.484 | 1.2 | 1.6516 / 58.5 | element 6 |
| 10 | 2543.972 | d10 | air |  |
| 11 | 103.308 | 4.5 | 1.50137 / 56.5 | element 7 |
| 12 | -38.149 | 0.2 | air |  |
| 13 | 64.331 | 5.3 | 1.5186 / 70.1 | element 8 |
| 14 | -31.533 | 1.4 | 1.7552 / 27.6 | element 9 |
| 15 | -368.87 | 0.8 | air |  |
| 16 | 29.048 | 3.6 | 1.6935 / 53.8 | element 10 |
| 17 | 44.423 | 40.2 | air |  |
| 18 | -18.138 | 2.1 | 1.76684 / 46.8 | element 11 |
| 19 | -28.876 | 0.2 | air |  |
| 20 | -4032.012 | 2.8 | 1.72825 / 28.3 | element 12 |
| 21 | -71.662 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.922 | mm | 0.429 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.636 | mm | 0.81 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 205.006 | mm | 0.82 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.755 | mm | 1.230036 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the front and rear parts of the third group, in the space behind
  surface 17; its exact place is not printed. Surface 18, the front of the rear part, is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

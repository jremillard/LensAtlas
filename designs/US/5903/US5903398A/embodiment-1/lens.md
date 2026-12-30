# Zoom lens, embodiment 1, f/4 to 5.8

- lens: US5903398A/embodiment-1
- source: US5903398A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 201.7
- f_number: 4 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 71.5 to 201.7 mm at f/4 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d8 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 71.5 | 4 | 1.251 | 20.673 | 18.998 | 37.496 |
| 2 | 109 | not given | 20.396 | 13.758 | 18.234 | 45.175 |
| 3 | 201.7 | 5.8 | 39.663 | 1.282 | 19.005 | 56.88 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.78 | 1.5 | 1.80518 / 25.46 | element 1 |
| 2 | 43.938 | 5.28 | 1.65844 / 50.85 | element 2 |
| 3 | -337.053 | d3 | air |  |
| 4 | 1422.876 | 1 | 1.63854 / 55.45 | element 3 |
| 5 | 19.632 | 3.72 | 1.80518 / 25.46 | element 4 |
| 6 | 47.092 | 2.58 | air |  |
| 7 | -47.367 | 1 | 1.7725 / 49.62 | element 5 |
| 8 | 113.795 | d8 | air |  |
| 9 | 87.857 | 3.27 | 1.48749 / 70.44 | element 6 |
| 10 | -60 | 0.15 | air |  |
| 11 | 47.37 | 4.48 | 1.5168 / 64.2 | element 7 |
| 12 | -47.544 | 1 | 1.80518 / 25.46 | element 8 |
| 13 | 833.769 | 0.15 | air |  |
| 14 | 38.803 | 2.78 | 1.48749 / 70.44 | element 9 |
| 15 | 336.359 | 1.5 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | infinity | 12.45 | air |  |
| 18 | 71.42 | 3.69 | 1.64769 / 33.84 | element 10 |
| 19 | -33.154 | 1.1 | 1.63854 / 55.45 | element 11 |
| 20 | -126.313 | 2.29 | air |  |
| 21 | -24.186 | 1.1 | 1.7725 / 49.62 | element 12 |
| 22 | -141.403 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.496 | mm | 0.429 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 109 | mm | 0.436 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.175 | mm | 0.654 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 201.7 | mm | 0.807 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.88 | mm | 1.2102 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has two plane surfaces, 16 and 17, without saying what they are. One of them is probably
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

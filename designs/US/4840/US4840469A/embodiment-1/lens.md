# Zoom lens, 12 elements, 71.5 to 205 mm, f/4.1 to 5.5

- lens: US4840469A/embodiment-1
- source: US4840469A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 205
- f_number: 4.1 to 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 71.5 to 205 mm at f/4.1 to 5.5. The table gives 3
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
| 1 | 71.5 | 4.1 | 1.782 | 16.005 | 55.65 |
| 2 | 115 | not given | 24.276 | 9.748 | 63.19 |
| 3 | 205 | 5.5 | 38.607 | 0.64 | 83.289 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.845 | 2.3 | 1.80458 / 25.5 | element 1 |
| 2 | 71.737 | 5.8 | 1.5168 / 64.1 | element 2 |
| 3 | -449.462 | 0.1 | air |  |
| 4 | 107.481 | 4.6 | 1.5168 / 64.1 | element 3 |
| 5 | -278.364 | d5 | air |  |
| 6 | -228.633 | 1.2 | 1.6935 / 53.8 | element 4 |
| 7 | 18.35 | 4 | 1.80458 / 25.5 | element 5 |
| 8 | 45.502 | 3.8 | air |  |
| 9 | -33.847 | 1.2 | 1.6935 / 53.8 | element 6 |
| 10 | 550.868 | d10 | air |  |
| 11 | 104.039 | 4.2 | 1.49782 / 82.6 | element 7 |
| 12 | -38.434 | 0.2 | air |  |
| 13 | 52.401 | 5.5 | 1.48749 / 70.2 | element 8 |
| 14 | -31.88 | 1.4 | 1.74 / 28.3 | element 9 |
| 15 | -126.224 | 0.8 | air |  |
| 16 | 32.945 | 4.6 | 1.62041 / 60.3 | element 10 |
| 17 | 182.768 | 13.1 | air |  |
| 18 | -181.312 | 1.6 | 1.76684 / 46.8 | element 11 |
| 19 | 24.638 | 9.8 | air |  |
| 20 | 113.747 | 3.2 | 1.62588 / 35.6 | element 12 |
| 21 | -66.352 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 55.65 | mm | 0.429 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 115 | mm | 0.46 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 63.19 | mm | 0.69 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 205 | mm | 0.82 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 83.289 | mm | 1.23 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the front and rear parts of the third group, in the space behind
  surface 17; its exact place is not printed. Surface 18, the front of the rear part, is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

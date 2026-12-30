# Zoom lens, 13 elements, 67 to 194 mm, f/4

- lens: US4504125A/embodiment-3
- source: US4504125A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67 to 194
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 67 to 194 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|
| 1 | 67 | 4 | 1.225 | 36.487 | 12.025 | 44.12 |
| 2 | 114 | 4 | 23.88 | 23.179 | 2.679 | 44.12 |
| 3 | 194 | 4 | 37.188 | 0.524 | 12.025 | 44.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.289 | 2.2 | 1.78472 / 25.68 | element 1 |
| 2 | 57.106 | 6.3 | 1.6228 / 57.06 | element 2 |
| 3 | 1616.56 | 0.15 | air |  |
| 4 | 85.153 | 4.4 | 1.6228 / 57.06 | element 3 |
| 5 | -2726.243 | d5 | air |  |
| 6 | -201.941 | 1.48 | 1.734 / 51.49 | element 4 |
| 7 | 23.917 | 3.2 | 1.78472 / 25.68 | element 5 |
| 8 | 36.601 | 4.5 | air |  |
| 9 | -57.526 | 1.48 | 1.72 / 50.25 | element 6 |
| 10 | 93.55 | 0.65 | air |  |
| 11 | 67.273 | 3 | 1.78472 / 25.68 | element 7 |
| 12 | -886.652 | d12 | air |  |
| 13 | 128.789 | 5.95 | 1.51823 / 58.96 | element 8 |
| 14 | -31.218 | 1.59 | 1.78472 / 25.68 | element 9 |
| 15 | -53.43 | d15 | air |  |
| 16 | 35.564 | 4.4 | 1.62012 / 49.66 | element 10 |
| 17 | -1685.808 | 1.9 | air |  |
| 18 | -315.291 | 1.96 | 1.78472 / 25.68 | element 11 |
| 19 | 156.572 | 46.57 | air |  |
| 20 | -20.109 | 1.96 | 1.7725 / 49.66 | element 12 |
| 21 | -35.524 | 0.29 | air |  |
| 22 | 125.208 | 4 | 1.53172 / 48.9 | element 13 |
| 23 | -86.763 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67 | mm | 0.268 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 44.12 | mm | 0.05 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 114 | mm | 0.456 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 44.12 | mm | 0.05 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.12 | mm | 0.05 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it moves together with the third group. Surface
  13, the front of that group, is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 15 elements, 28.6 to 131 mm, f/4 to 4.6

- lens: US4657351A/embodiment-4
- source: US4657351A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 28.6 to 131
- f_number: 4 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "High magnification change rate zoom lens
system". It has 15 elements with spherical surfaces only. The focal length is 28.6 to 131 mm at f/4
to 4.6. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|
| 1 | 28.6 | 4 | 0.5 | 20.53 | 8.04 | 39.50956 |
| 2 | 35 | not given | 4.8 | 17.63 | 7.11 | 43.73049 |
| 3 | 50 | not given | 12.11 | 12.92 | 5.38 | 51.51799 |
| 4 | 105 | not given | 25.25 | 4.13 | 2.48 | 64.59901 |
| 5 | 131 | 4.6 | 28.69 | 1.2 | 2.14 | 66.1467 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.9 | 2 | 1.86074 / 23 | element 1 |
| 2 | 59.15 | 11 | 1.67025 / 57.58 | element 2 |
| 3 | -231.5 | 0.1 | air |  |
| 4 | 37.98 | 5.8 | 1.60311 / 60.68 | element 3 |
| 5 | 87 | d5 | air |  |
| 6 | 67.72 | 1 | 1.84042 / 43.3 | element 4 |
| 7 | 15.65 | 6 | air |  |
| 8 | -22.37 | 1 | 1.84042 / 43.3 | element 5 |
| 9 | 50.26 | 1 | air |  |
| 10 | 45.15 | 5 | 1.86074 / 23 | element 6 |
| 11 | -22.3 | 1 | 1.80411 / 46.43 | element 7 |
| 12 | -115.09 | d12 | air |  |
| 13 | 54.28 | 3 | 1.5168 / 64.12 | element 8 |
| 14 | -80.49 | 0.1 | air |  |
| 15 | 30.95 | 5.4 | 1.51835 / 60.34 | element 9 |
| 16 | -27.32 | 1.2 | 1.79504 / 28.57 | element 10 |
| 17 | -149.84 | d17 | air |  |
| 18 | 63.81 | 4.5 | 1.5168 / 64.12 | element 11 |
| 19 | -214.02 | 5 | air |  |
| 20 | -107.54 | 1 | 1.79668 / 45.52 | element 12 |
| 21 | 36.93 | 2 | air |  |
| 22 | -498.39 | 4.5 | 1.5168 / 64.12 | element 13 |
| 23 | -27.08 | 0.1 | air |  |
| 24 | 32.7 | 9.5 | 1.5168 / 64.12 | element 14 |
| 25 | -20.14 | 1 | 1.79631 / 40.98 | element 15 |
| 26 | -211.97 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.24 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 105 | mm | 0.42 | printed | Embodiment 4 in text.md |
| f_5 | focal length | position 5 | 131 | mm | 0.524 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the short end the table gives 28.81 mm instead of the printed 28.6; the other four focal
  lengths agree.
- The image does not stay in place behind the last surface: the last group moves too.
- The table was read by an AI from the text of the patent and traced before it was taken.

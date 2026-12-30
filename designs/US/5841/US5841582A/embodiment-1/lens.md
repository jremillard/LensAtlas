# Zoom lens for photographic printers, 11 elements, 34.58 to 132.97 mm, f/6.2 to 8

- lens: US5841582A/embodiment-1
- source: US5841582A
- example: Embodiment 1 in text.md
- type: printing lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.58 to 132.97
- f_number: 6.2 to 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a photographic printer by Fuji Photo Film. It makes paper prints at three
magnifications; the table runs from the paper to the negative and ends with a block of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.4.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | d5 | d12 | d15 | d26 | F-number | image height |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 34.58 | -0.07143 | 421.954 | 1.398 | 69.487 | 6.138 | 66.75426 | 6.2 | 6.72 |
| 2 | 73.25 | -0.15015 | 427.004 | 8.879 | 30.009 | 4.404 | 95.31614 | 6.9 | 21.4 |
| 3 | 132.97 | -0.33333 | 395.892 | 13.981 | 6.796 | 1.299 | 147.7597 | 8 | 21.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.017 | 2.5 | 1.78472 / 25.7 | element 1 |
| 2 | 51.017 | 13.76 | 1.48749 / 70.4 | element 2 |
| 3 | -210.049 | 0.3 | air |  |
| 4 | 46.068 | 10 | 1.6228 / 56.9 | element 3 |
| 5 | 1173.864 | d5 | air |  |
| 6 | 4601.926 | 1.5 | 1.618 / 63.4 | element 4 |
| 7 | 25.209 | 6.65 | air |  |
| 8 | -60.038 | 1.68 | 1.80235 / 46.7 | element 5 |
| 9 | 57.765 | 4.08 | air |  |
| 10 | 51.585 | 6.78 | 1.71736 / 29.5 | element 6 |
| 11 | -29.352 | 1.25 | 1.80235 / 46.7 | element 7 |
| 12 | 723.361 | d12 | air |  |
| 13 | -35.369 | 1.25 | 1.65016 / 39.3 | element 8 |
| 14 | 126.739 | 3.75 | 1.71736 / 29.5 | element 9 |
| 15 | -48.365 | d15 | air |  |
| 16 | 44.614 | 4.55 | 1.62588 / 35.6 | element 10 |
| 17 | -111.616 | 7.88 | air |  |
| 18 | -57.141 | 1.5 | 1.7495 / 35 | element 11 |
| 19 | 23.161 | 8.75 | 1.497 / 81.6 | element 12 |
| 20 | -22.928 | 3.1 | air |  |
| 21 | -17.279 | 1.63 | 1.801 / 35 | element 13 |
| 22 | -31.359 | 0.5 | air |  |
| 23 | -113.996 | 8 | 1.54072 / 47.2 | element 14 |
| 24 | -23.332 | 0 | air |  |
| 25 | infinity | 45 | 1.51633 / 64.1 | prism |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.58 | mm | 0.138 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 73.25 | mm | 0.293 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 132.97 | mm | 0.532 | printed | Embodiment 1 in text.md |
| magnification_1 | magnification | position 1 | -0.07143 |  | 0.0005 | printed | Table 1, text.md |
| bf_1 | distance of the image from the last surface | position 1 | 66.76 | mm | 0.401 | printed | Table 1, text.md |
| magnification_2 | magnification | position 2 | -0.15015 |  | 0.0005 | printed | Table 1, text.md |
| bf_2 | distance of the image from the last surface | position 2 | 95.33 | mm | 0.572 | printed | Table 1, text.md |
| magnification_3 | magnification | position 3 | -0.33333 |  | 0.0005 | printed | Table 1, text.md |
| bf_3 | distance of the image from the last surface | position 3 | 147.73 | mm | 0.886 | printed | Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say whether the F-numbers are those for light from infinity or the effective
  ones at the printed magnifications. Divided by 1 + magnification they are nearly the same at all
  positions (5.8, 6.0 and 6.0), so they are probably the effective ones. The beam in this file is
  then up to a quarter too narrow.
- The table of the variable spaces lists them the other way round: its first line holds D_A at the
  three magnifications, the second D_B, the third D_C. Only so the focal lengths, the image
  distances and the groups fit.
- The patent prints magnifications, not object distances. The object distance from surface 1 is
  calculated from the printed magnification; the image then falls at the printed finite back focal
  length.
- Light goes from the paper print to the negative in the table; in the printer it goes the other
  way. The magnification is that of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens for photographic printers, 11 elements, 34.64 to 133.26 mm, f/6.2 to 8

- lens: US5841582A/embodiment-3
- source: US5841582A
- example: Embodiment 3 in text.md
- type: printing lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.64 to 133.26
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
| 1 | 34.64 | -0.07143 | 421.998 | 1.768 | 69.324 | 6.562 | 65.89202 | 6.2 | 6.72 |
| 2 | 73.67 | -0.15015 | 427.205 | 9.487 | 30.033 | 5.291 | 93.5031 | 6.9 | 21.4 |
| 3 | 133.26 | -0.33333 | 395.823 | 14.162 | 6.672 | 1.943 | 146.5655 | 8 | 21.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.451 | 2.5 | 1.80518 / 25.7 | element 1 |
| 2 | 49.202 | 13.76 | 1.48749 / 70.4 | element 2 |
| 3 | -197.074 | 0.3 | air |  |
| 4 | 45.479 | 10 | 1.6228 / 56.9 | element 3 |
| 5 | 3204.041 | d5 | air |  |
| 6 | 9838.129 | 1.5 | 1.618 / 63.4 | element 4 |
| 7 | 25.312 | 6.65 | air |  |
| 8 | -58.035 | 1.68 | 1.80235 / 46.7 | element 5 |
| 9 | 58.17 | 3.97 | air |  |
| 10 | 50.294 | 6.78 | 1.71736 / 29.5 | element 6 |
| 11 | -29.071 | 1.25 | 1.80235 / 46.7 | element 7 |
| 12 | 526.807 | d12 | air |  |
| 13 | -35.781 | 1.25 | 1.65016 / 39.3 | element 8 |
| 14 | 127.478 | 3.75 | 1.71736 / 29.5 | element 9 |
| 15 | -47.741 | d15 | air |  |
| 16 | 44.397 | 4.55 | 1.62588 / 35.6 | element 10 |
| 17 | -117.249 | 8.33 | air |  |
| 18 | -57.051 | 1.5 | 1.7495 / 35 | element 11 |
| 19 | 22.966 | 8.75 | 1.497 / 81.6 | element 12 |
| 20 | -22.893 | 3.1 | air |  |
| 21 | -17.401 | 1.63 | 1.801 / 35 | element 13 |
| 22 | -32.212 | 0.5 | air |  |
| 23 | -125.51 | 8 | 1.54072 / 47.2 | element 14 |
| 24 | -23.408 | 0 | air |  |
| 25 | infinity | 45 | 1.51633 / 64.1 | prism |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.64 | mm | 0.139 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 73.67 | mm | 0.295 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 133.26 | mm | 0.533 | printed | Embodiment 3 in text.md |
| magnification_1 | magnification | position 1 | -0.07143 |  | 0.0005 | printed | Table 7, text.md |
| bf_1 | distance of the image from the last surface | position 1 | 65.89 | mm | 0.395 | printed | Table 7, text.md |
| magnification_2 | magnification | position 2 | -0.15015 |  | 0.0005 | printed | Table 7, text.md |
| bf_2 | distance of the image from the last surface | position 2 | 93.53 | mm | 0.561 | printed | Table 7, text.md |
| magnification_3 | magnification | position 3 | -0.33333 |  | 0.0005 | printed | Table 7, text.md |
| bf_3 | distance of the image from the last surface | position 3 | 146.72 | mm | 0.88 | printed | Table 7, text.md |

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
- The table prints the index 1.78472 / 25.7 for the first lens, as in the first embodiment. With
  1.80518 the printed focal length of the first group (60.54 mm instead of 59.8) and all focal
  lengths and image distances come out, so 1.80518 is used. The Abbe number of that glass is 25.4;
  the printed 25.7 is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.

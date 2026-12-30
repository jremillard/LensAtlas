# Zoom lens, 19 elements, 799.9996 to 1200 mm, f/4 to 6

- lens: US5442486A/embodiment-1
- source: US5442486A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 799.9996 to 1200
- f_number: 4 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Super-telephoto zoom lens". It has 19 elements
with spherical surfaces only. The focal length is 799.9996 to 1200 mm at f/4 to 6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d14 | d17 | d24 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 799.9996 | 4 | 196.5594 | 24.82 | 51.7644 | 43.2728 | 30 | 134.8937 |
| 2 | 1000 | not given | 196.5594 | 24.82 | 58.1784 | 20.429 | 46.4299 | 134.8937 |
| 3 | 1199.9998 | 6 | 196.5594 | 24.82 | 63.5223 | 1.7267 | 59.7882 | 134.8937 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 709.7 | 17 | 1.49782 / 82.3 | element 1 |
| 2 | -1279.405 | 1 | air |  |
| 3 | 398.378 | 24 | 1.49782 / 82.3 | element 2 |
| 4 | -676.2 | 7.6 | air |  |
| 5 | -616.347 | 8 | 1.7495 / 35.2 | element 3 |
| 6 | 854.347 | 2 | air |  |
| 7 | 285.133 | 18 | 1.49782 / 82.3 | element 4 |
| 8 | 2286.353 | d8 | air |  |
| 9 | -2232.426 | 8 | 1.7847 / 26.1 | element 5 |
| 10 | -269.584 | 4 | 1.6516 / 58.5 | element 6 |
| 11 | 211.055 | 12.8 | air |  |
| 12 | 766.146 | 8 | 1.60342 / 38.1 | element 7 |
| 13 | -182.948 | 3.5 | 1.6516 / 58.5 | element 8 |
| 14 | 145.091 | d14 | air |  |
| 15 | 235.889 | 2.9 | 1.7495 / 35.2 | element 9 |
| 16 | 154.083 | 11 | 1.49782 / 82.3 | element 10 |
| 17 | -158.414 | d17 | air |  |
| 18 | 156.127 | 7 | 1.74077 / 27.6 | element 11 |
| 19 | -127.239 | 2 | 1.713 / 54 | element 12 |
| 20 | 89.694 | 6.3 | air |  |
| 21 | -105.06 | 2.5 | 1.6968 / 55.6 | element 13 |
| 22 | 172.585 | 1.5 | air |  |
| 23 | 96.524 | 4 | 1.60342 / 38.1 | element 14 |
| 24 | 115.032 | d24 | air |  |
| 25 | 131.911 | 11.7 | 1.48749 / 70.2 | element 15 |
| 26 | -87.486 | 0.35 | air |  |
| 27 | 187.653 | 5.6 | 1.48749 / 70.2 | element 16 |
| 28 | -505.669 | 4.2 | air |  |
| 29 | -89.875 | 3.55 | 1.7495 / 35.2 | element 17 |
| 30 | 203.711 | 7.45 | 1.65844 / 50.8 | element 18 |
| 31 | -152.769 | 60 | air |  |
| 32 | infinity | d32 | air |  |
| 33 | infinity | 2 | 1.5168 / 64.1 | element 19 |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 799.9996 | mm | 3.2 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 134.8937 | mm | 4.7999976 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1000 | mm | 4 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 134.8937 | mm | 6 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 1199.9998 | mm | 4.8 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 134.8937 | mm | 7.1999988 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop S behind the cemented lens at the end of the first lens unit
  (surface 17) and in front of the second lens unit. The distance is not printed.
- Near setting, printed too: for an object at 9272.76 in front of surface 1 the spaces are d8 =
  214.5725 and d14 = 6.8069, the others stay; the magnifications are -0.0901, -0.1126 and -0.1351
  and the image stays in place. The table gives exactly that.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens, 10 elements, 1 mm, f/2

- lens: US6038078A/table-4
- source: US6038078A
- example: Table 4 in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/2.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2563 | 0.0496 | 1.5814 / 40.7 | element 1 |
| 2 | 0.4463 | 0.1824 | 1.497 / 81.5 | element 2 |
| 3 | 12.0837 | 0.0017 | air |  |
| 4 | 0.4186 | 0.1333 | 1.595 / 61.3 | element 3 |
| 5 | 2.3358 | 0.2248 | air |  |
| 6 | -2.7687 | 0.0221 | 1.5371 / 57.7 | element 4 |
| 7 | 0.2274 | 0.0647 | air |  |
| 8 | 0.306 | 0.0441 | 1.7598 / 31.7 | element 5 |
| 9 | 5.2947 | 0.022 | air |  |
| 10 | 2.1129 | 0.0193 | 1.7144 / 29.3 | element 6 |
| 11 | 0.3018 | 0.1212 | air |  |
| 12 | -0.2292 | 0.0248 | 1.718 / 29.9 | element 7 |
| 13 | 0.4935 | 0.0896 | 1.6204 / 60.3 | element 8 |
| 14 | -0.4081 | 0.0437 | air |  |
| 15 | 3.5109 | 0.0976 | 1.6663 / 49.1 | element 9 |
| 16 | -0.4402 | 0.0017 | air |  |
| 17 | 0.6401 | 0.0702 | 1.6798 / 45.1 | element 10 |
| 18 | 26.5577 | 0.1299 | air |  |
| 19 | infinity | 0.3583 | 1.5163 / 64.1 | plate |
| 20 | infinity | 6.28805e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 4 in text.md |
| F2 | focal length of surfaces 6 to 11 |  | -0.46 |  | 0.006 | printed | Table 4 in text.md |
| F3 | focal length of surfaces 12 to 18 |  | 0.44 |  | 0.006 | printed | Table 4 in text.md |
| F2S | focal length of surfaces 10 to 11 |  | -0.5 |  | 0.006 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1.
- F-number: the text says 1.8 to 2.0 for all embodiments.
- The image falls on the last surface of the glass block (within 0.0001).
- Focus on a near screen (magnification 0.012): the spaces 9 and 11 become 0.0308 and 0.1124. With
  them the calculated screen distance is 83.35 in front of surface 1, and the image stays within
  0.0001 of the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.

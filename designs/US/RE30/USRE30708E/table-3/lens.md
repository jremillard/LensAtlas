# Telephoto lens with focusing by one inner group, 7 elements, 100 mm

- lens: USRE30708E/table-3
- source: USRE30708E
- example: Table 3, FIG. 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.58756
- reading: AI

## Description

A telephoto lens for a camera, by Canon, scaled to a focal length of 100. Only the last two elements
move when it is focused, so little weight has to be moved. The patent is a reissue; table 1 of it is
in LensAtlas as US4045128A.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4.5 for drawings.
- Field: not given in the text.
- Image plane: the paraxial focus, the last thickness.

| position | focal length | object distance | d10 | d14 |
|---|---|---|---|---|
| 1 | 100 | infinity | 2.25 | 40.4835 |
| 2 | 83.73 | 918.95 | 10.208 | 32.5261 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.6001 | 3.625 | 1.48749 / 70.1 | element 1 |
| 2 | -33.1516 | 2.089 | air |  |
| 3 | -28.6739 | 1.25 | 1.80610 / 40.9 | element 2 |
| 4 | -316.5437 | 0.125 | air |  |
| 5 | 41.3109 | 3.25 | 1.48749 / 70.1 | element 3 |
| 6 | -57.4105 | 24.974 | air |  |
| 7 | 12.8482 | 0.875 | 1.71300 / 53.9 | element 4 |
| 8 | 22.5379 | 0.125 | air |  |
| 9 | 22.9059 | 0.5 | 1.57250 / 57.7 | element 5 |
| 10 | 10.4573 | d10 | air |  |
| 11 | 37.1996 | 0.75 | 1.75520 / 27.5 | element 6 |
| 12 | 96.1965 | 0.125 | air |  |
| 13 | 86.0176 | 0.625 | 1.71300 / 53.9 | element 7 |
| 14 | 19.462 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Table 3, text.md |
| f_2 | focal length | position 2 | 83.73 | mm | 0.34 | printed | Table 3, text.md |
| track_1 | surface 1 to image | position 1 | 81.05 | mm | 0.05 | printed | Table 3, text.md |
| track_2 | surface 1 to image | position 2 | 81.05 | mm | 0.05 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object of position 2 is 1000 from the image plane, as printed. That is 918.95 in front of
  surface 1.
- The diaphragm stands still behind the last element. The patent does not print its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.

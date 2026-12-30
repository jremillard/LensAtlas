# Video lens, 12 elements, 9.2 to 52.413 mm, f/1.45 to 1.86

- lens: US5100223A/embodiment-2
- source: US5100223A
- example: Second embodiment in text.md
- type: video lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 9.2 to 52.413
- f_number: 1.45 to 1.86
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 12
elements with spherical surfaces only. The focal length is 9.2 to 52.413 mm at f/1.45 to 1.86. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d10 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.2 | 2000 | 1.45 | 1 | 23.67 | 13.477 | 2.043 | 5.507048 |
| 2 | 29.916 | 2000 | not given | 16.122 | 8.548 | 10.204 | 5.317 | 5.465032 |
| 3 | 52.413 | 2000 | 1.86 | 21.184 | 3.486 | 12.16 | 3.36 | 5.462793 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.323 | 1.2 | 1.80518 / 25.5 | element 1 |
| 2 | 29.049 | 5.8 | 1.58913 / 61.2 | element 2 |
| 3 | -98.742 | 0.2 | air |  |
| 4 | 22.618 | 2.9 | 1.58913 / 61.2 | element 3 |
| 5 | 38.228 | d5 | air |  |
| 6 | 38.228 | 0.9 | 1.58913 / 61.2 | element 4 |
| 7 | 9.204 | 4.6 | air |  |
| 8 | -13.029 | 0.9 | 1.67003 / 47.2 | element 5 |
| 9 | 11.866 | 3 | 1.80518 / 25.5 | element 6 |
| 10 | 460.189 | d10 | air |  |
| 11 | 72.97 | 2 | 1.744 / 44.9 | element 7 |
| 12 | -72.97 | 0.2 | air |  |
| 13 | 40.893 | 2.8 | 1.744 / 44.9 | element 8 |
| 14 | -40.893 | 0.4 | air |  |
| 15 | -26.988 | 0.9 | 1.80518 / 25.5 | element 9 |
| 16 | -99.444 | d16 | air |  |
| 17 | 65.877 | 0.9 | 1.80518 / 25.5 | element 10 |
| 18 | 12.754 | 4.1 | 1.6779 / 55.5 | element 11 |
| 19 | -41.776 | 0.2 | air |  |
| 20 | 23.911 | 1.9 | 1.70154 / 41.1 | element 12 |
| 21 | 145.361 | d21 | air |  |
| 22 | infinity | 8 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.0368 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 52.413 | mm | 0.21 | printed | Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for an object 2 m in front of surface 1; there the image stays in place
  within 0.02 mm at all positions. The object distance 2000 mm is entered.
- The last two surfaces are a plane plate of 8 mm (filter and window of the camera tube or chip)
  whose index is not printed; it is entered as air. With glass of the index 1.516 the image lies 2.7
  mm further back and the spherical aberration is a little smaller.
- The middle focal length is printed as 59.938, longer than the longest. The spaces give 29.92, so
  29.938 is probably meant. It is not used as an expected value.
- The table was read by an AI from the text of the patent and traced before it was taken.

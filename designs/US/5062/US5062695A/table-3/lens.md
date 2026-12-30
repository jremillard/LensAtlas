# Zoom projection lens, 11 elements, 62.4 to 100 mm

- lens: US5062695A/table-3
- source: US5062695A
- example: Example 3 (Table 3) in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 62.4 to 100
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use
in a microfilm projection apparatus". It has 11 elements with spherical surfaces only. The focal
length is 62.4 to 100 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d5 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|
| 1 | 100 | 1049.218 | 0.66 | 14.9 | 31.9 | -0.01052152 |
| 2 | 79.8 | 1048.796 | 11.53 | 12.69 | 23.25 | 0.05964887 |
| 3 | 62.4 | 1050.424 | 22.4 | 13.94 | 11.12 | 0.07899153 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.66 | 1.89 | 1.6195 / 43.1 | element 1 |
| 2 | 38.49 | 0.44 | air |  |
| 3 | -366.98 | 1.68 | 1.713 / 53.9 | element 2 |
| 4 | 28.81 | 0.59 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 23.94 | 6.16 | 1.4931 / 83.6 | element 3 |
| 7 | -83.35 | 0.77 | air |  |
| 8 | 28.37 | 3.71 | 1.4931 / 83.6 | element 4 |
| 9 | 215.76 | 0.44 | air |  |
| 10 | 25.52 | 3.08 | 1.4931 / 83.6 | element 5 |
| 11 | 103.54 | 1.84 | air |  |
| 12 | -46.35 | 5.45 | 1.85 / 40 | element 6 |
| 13 | 20.32 | 3.74 | air |  |
| 14 | 49.2 | 3.63 | 1.6195 / 43.1 | element 7 |
| 15 | -64.09 | d15 | air |  |
| 16 | -18.76 | 1.32 | 1.7725 / 49.8 | element 8 |
| 17 | 206.65 | 1.21 | air |  |
| 18 | -109.93 | 3.63 | 1.6129 / 37 | element 9 |
| 19 | -67.29 | 0.55 | air |  |
| 20 | 83.23 | 6.82 | 1.6129 / 37 | element 10 |
| 21 | -49.43 | d21 | air |  |
| 22 | infinity | 3.3 | 1.5168 / 64.2 | element 11 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Example 3 (Table 3) in text.md |
| f_2 | focal length | position 2 | 79.8 | mm | 0.319 | printed | Example 3 (Table 3) in text.md |
| f_3 | focal length | position 3 | 62.4 | mm | 0.25 | printed | Example 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the screen, on the enlargement side. Its distance is not printed; it is calculated from
  the printed magnifications of 1/9, 1/12 and 1/16. The image then lies within 0.1 mm of the rear
  face of the film holder (the last glass plate), as the text says, and the distance from the screen
  to the film stays the same within 4 mm.
- The patent prints 0.87 for the ratio of the length to the focal length of position 1; the table
  gives 0.866.
- The table was read by an AI from the text of the patent and traced before it was taken.

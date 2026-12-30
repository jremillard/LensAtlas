# Zoom projection lens, 11 elements, 62.2 to 100 mm

- lens: US5062695A/table-4
- source: US5062695A
- example: Example 4 (Table 4) in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 62.2 to 100
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use
in a microfilm projection apparatus". It has 11 elements with spherical surfaces only. The focal
length is 62.2 to 100 mm. The table gives 3 positions.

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
| 1 | 100 | 1044.647 | 0.63 | 14.19 | 34.58 | 0.0750789 |
| 2 | 79.4 | 1040.564 | 11.75 | 12.11 | 25.54 | 0.09284907 |
| 3 | 62.2 | 1044.053 | 22.78 | 13.48 | 13.14 | 0.06846714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.59 | 1.88 | 1.6195 / 43.1 | element 1 |
| 2 | 39.94 | 0.52 | air |  |
| 3 | -313.66 | 1.67 | 1.713 / 53.9 | element 2 |
| 4 | 28.38 | 0.63 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 23.88 | 5.65 | 1.4931 / 83.6 | element 3 |
| 7 | -83.13 | 0.74 | air |  |
| 8 | 28.24 | 3.7 | 1.4931 / 83.6 | element 4 |
| 9 | 256.78 | 0.21 | air |  |
| 10 | 25.17 | 3.49 | 1.4931 / 83.6 | element 5 |
| 11 | 103.26 | 1.83 | air |  |
| 12 | -46.23 | 4.22 | 1.85 / 40 | element 6 |
| 13 | 20.25 | 3.62 | air |  |
| 14 | 72.05 | 3.63 | 1.6195 / 43.1 | element 7 |
| 15 | -48.89 | d15 | air |  |
| 16 | -18.94 | 1.2 | 1.7725 / 49.8 | element 8 |
| 17 | 566.01 | 1.93 | air |  |
| 18 | -101.9 | 3.65 | 1.6129 / 37 | element 9 |
| 19 | -68.99 | 0.52 | air |  |
| 20 | 90.7 | 5.75 | 1.6129 / 37 | element 10 |
| 21 | -51.46 | d21 | air |  |
| 22 | infinity | 3.14 | 1.5168 / 64.2 | element 11 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Example 4 (Table 4) in text.md |
| f_2 | focal length | position 2 | 79.4 | mm | 0.318 | printed | Example 4 (Table 4) in text.md |
| f_3 | focal length | position 3 | 62.2 | mm | 0.249 | printed | Example 4 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the screen, on the enlargement side. Its distance is not printed; it is calculated from
  the printed magnifications of 1/9, 1/12 and 1/16. The image then lies within 0.1 mm of the rear
  face of the film holder (the last glass plate), as the text says, and the distance from the screen
  to the film stays the same within 4 mm.
- The patent prints 0.86 for the ratio of the length to the focal length of position 1; the table
  gives 0.863.
- The table was read by an AI from the text of the patent and traced before it was taken.

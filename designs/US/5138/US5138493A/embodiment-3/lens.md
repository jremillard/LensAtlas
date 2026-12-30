# Projection lens, 13 elements, 87.1 to 104.7 mm, f/12.6 to 10.3

- lens: US5138493A/embodiment-3
- source: US5138493A
- example: Table 3 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 87.1 to 104.7
- f_number: 12.6 to 10.3
- magnification: 1/7.53 to 1/9.73
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 87.1 to 104.7 mm at f/12.6 to 10.3. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d1 | d6 | d12 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 104.7 | 958.813 | 12.6 | 1 | 5.7 | 2.6 | 19.05 | -8.675e-06 |
| 2 | 94.9 | 963.229 | 11.3 | 9.39 | 4.02 | 4.28 | 10.66 | -3.8198e-06 |
| 3 | 87.1 | 974.531 | 10.3 | 15.98 | 2.53 | 5.77 | 4.07 | -5.278e-06 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 18.37 | 4.1 | 1.5176 / 53.5 | element 1 |
| 3 | -97.62 | 1.1 | 1.85 / 40 | element 2 |
| 4 | 60.84 | 0.15 | air |  |
| 5 | 25.51 | 2.2 | 1.6405 / 60.1 | element 3 |
| 6 | 55.42 | d6 | air |  |
| 7 | 26.6 | 4 | 1.5174 / 52.2 | element 4 |
| 8 | -43.02 | 1.2 | 1.85 / 40 | element 5 |
| 9 | 14.66 | 3.8 | 1.4875 / 70.4 | element 6 |
| 10 | 76.29 | 2.8 | air |  |
| 11 | 51.51 | 3.8 | 1.6889 / 31.2 | element 7 |
| 12 | -39.05 | d12 | air |  |
| 13 | -15.56 | 4 | 1.5927 / 35.3 | element 8 |
| 14 | -10.68 | 1.3 | 1.85 / 40 | element 9 |
| 15 | -3320.49 | 6.5 | air |  |
| 16 | 85.54 | 4.8 | 1.7847 / 25.8 | element 10 |
| 17 | -58.83 | 2.9 | air |  |
| 18 | -25.61 | 2.1 | 1.85 / 40 | element 11 |
| 19 | -98.07 | 7.8 | air |  |
| 20 | -26.37 | 6.2 | 1.7495 / 50 | element 12 |
| 21 | -23.01 | d21 | air |  |
| 22 | infinity | 3 | 1.5168 / 64.2 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 104.7 | mm | 0.419 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 94.9 | mm | 0.38 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 87.1 | mm | 0.348 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects microfilm onto the screen of a reader. It is given here with the light from the
  screen to the film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. The magnifications then come out as
  1/7.53, 1/8.61, 1/9.73; the table prints 1/7.5, 1/8.5 and 1/9.5.
- The printed effective F-numbers on the film side are 15.4, 13.5, 12.1. The F-numbers here are
  those for a distant object with the same opening of the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

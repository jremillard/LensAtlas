# Projection lens, 13 elements, 85.1 to 102 mm, f/12 to 9.84

- lens: US5138493A/embodiment-2
- source: US5138493A
- example: Table 2 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 85.1 to 102
- f_number: 12 to 9.84
- magnification: 1/7.68 to 1/9.89
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 85.1 to 102 mm at f/12 to 9.84. The table gives 3
positions.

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

| position | focal length | object distance | F-number | d1 | d6 | d13 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 102 | 970.194 | 12 | 1.07 | 4.73 | 5.3 | 19.14 | 7.1995e-06 |
| 2 | 92.8 | 975.779 | 10.8 | 8.42 | 3.25 | 7.13 | 11.43 | -5.1298e-06 |
| 3 | 85.1 | 985.973 | 9.84 | 14.35 | 1.95 | 8.79 | 5.14 | 3.606e-07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 17.49 | 4.09 | 1.5176 / 53.5 | element 1 |
| 3 | -66.09 | 1 | 1.85 / 40 | element 2 |
| 4 | 61.19 | 0.15 | air |  |
| 5 | 28.9 | 1.96 | 1.6405 / 60.1 | element 3 |
| 6 | 81.34 | d6 | air |  |
| 7 | 30 | 4.22 | 1.5407 / 47.2 | element 4 |
| 8 | -30 | 1 | 1.85 / 40 | element 5 |
| 9 | 16.25 | 1.54 | air |  |
| 10 | 18.8 | 3.64 | 1.4875 / 70.4 | element 6 |
| 11 | 103.44 | 0.82 | air |  |
| 12 | 72.41 | 3.18 | 1.62 / 36.3 | element 7 |
| 13 | -32.4 | d13 | air |  |
| 14 | -18.17 | 4.44 | 1.62 / 36.3 | element 8 |
| 15 | -10.79 | 1 | 1.85 / 40 | element 9 |
| 16 | -260.56 | 7.1 | air |  |
| 17 | 60.84 | 5.29 | 1.8052 / 25.4 | element 10 |
| 18 | -60.84 | 2.71 | air |  |
| 19 | -26.57 | 1.5 | 1.85 / 40 | element 11 |
| 20 | -255.26 | 7.53 | air |  |
| 21 | -21.24 | 5.6 | 1.5182 / 59 | element 12 |
| 22 | -19.86 | d22 | air |  |
| 23 | infinity | 3 | 1.5168 / 64.2 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 92.8 | mm | 0.371 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 85.1 | mm | 0.34 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects microfilm onto the screen of a reader. It is given here with the light from the
  screen to the film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. The magnifications then come out as
  1/7.68, 1/8.75, 1/9.89; the table prints 1/7.5, 1/8.5 and 1/9.5.
- The printed effective F-numbers on the film side are 15.2, 13.4, 12. The F-numbers here are those
  for a distant object with the same opening of the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

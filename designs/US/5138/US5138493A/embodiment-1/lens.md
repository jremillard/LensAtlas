# Projection lens, 13 elements, 86 to 103.3 mm, f/12.3 to 10

- lens: US5138493A/embodiment-1
- source: US5138493A
- example: Table 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 86 to 103.3
- f_number: 12.3 to 10
- magnification: 1/7.65 to 1/9.81
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 86 to 103.3 mm at f/12.3 to 10. The table gives 3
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
| 1 | 103.3 | 967.128 | 12.3 | 1 | 4.69 | 4.67 | 20.41 | -6.1977e-06 |
| 2 | 93.9 | 971.441 | 11 | 9.24 | 3.22 | 6.4 | 11.92 | 3.6377e-06 |
| 3 | 86 | 978.631 | 10 | 15.86 | 1.96 | 7.96 | 4.99 | 1.1048e-06 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 17.64 | 4.12 | 1.5145 / 54.6 | element 1 |
| 3 | -109.5 | 1 | 1.85 / 40 | element 2 |
| 4 | 65.54 | 0.15 | air |  |
| 5 | 23.9 | 1.96 | 1.64 / 60.1 | element 3 |
| 6 | 41.2 | d6 | air |  |
| 7 | 30.01 | 4.22 | 1.5174 / 52.2 | element 4 |
| 8 | -33.69 | 1 | 1.85 / 40 | element 5 |
| 9 | 15.23 | 0.26 | air |  |
| 10 | 15.36 | 5.2 | 1.4875 / 70.4 | element 6 |
| 11 | -96.82 | 0.2 | air |  |
| 12 | 138.63 | 2.9 | 1.7847 / 26.1 | element 7 |
| 13 | -60.81 | d13 | air |  |
| 14 | -17.44 | 5.07 | 1.6477 / 33.8 | element 8 |
| 15 | -9.4 | 1 | 1.85 / 40 | element 9 |
| 16 | 7063.14 | 6.68 | air |  |
| 17 | 81.44 | 5.05 | 1.8052 / 25.5 | element 10 |
| 18 | -55.47 | 3.88 | air |  |
| 19 | -21.61 | 1.5 | 1.85 / 40 | element 11 |
| 20 | -67.54 | 4.58 | air |  |
| 21 | -25.65 | 7.38 | 1.5182 / 59 | element 12 |
| 22 | -20.42 | d22 | air |  |
| 23 | infinity | 3 | 1.5168 / 64.2 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.3 | mm | 0.413 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 93.9 | mm | 0.376 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 86 | mm | 0.344 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects microfilm onto the screen of a reader. It is given here with the light from the
  screen to the film, as in the patent. The film touches the last glass plate.
- The patent does not print the distance of the screen. The object distances here are calculated so
  that the image falls on the film side of the glass plate. The magnifications then come out as
  1/7.65, 1/8.71, 1/9.81; the table prints 1/7.5, 1/8.5 and 1/9.5.
- The printed effective F-numbers on the film side are 15.3, 13.4, 12. The F-numbers here are those
  for a distant object with the same opening of the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/8

- lens: US4805999A/table-3
- source: US4805999A
- example: Table 3 in text.md
- type: copying zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 187.36 to 215.1
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification lens
system with constant object-image distance". It has 8 elements with spherical surfaces only. The
focal length is 187.36 to 215.1 mm at f/8. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | magnification | object distance | d2 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 187.4 | -0.5 | 518.756 | 10.934 | 9.066 | 6.208 | 13.792 | 232.912 |
| 2 | 202.81 | -0.64 | 471.017 | 4.557 | 15.443 | 13.539 | 6.461 | 280.6501 |
| 3 | 215.1 | -1 | 375.834 | 0.5 | 19.5 | 19.5 | 0.5 | 375.8333 |
| 4 | 202.81 | -1.563 | 280.608 | 6.461 | 13.539 | 15.443 | 4.557 | 471.1199 |
| 5 | 187.36 | -2 | 232.912 | 13.792 | 6.208 | 9.066 | 10.934 | 518.7562 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -285.098 | 3.5 | 1.56732 / 42.82 | element 1 |
| 2 | 703.432 | d2 | air |  |
| 3 | 57.407 | 13.959 | 1.77249 / 49.6 | element 2 |
| 4 | -1670.787 | 4.571 | air |  |
| 5 | -395.437 | 2.465 | 1.65332 / 39.72 | element 3 |
| 6 | 44.192 | 2.537 | air |  |
| 7 | 83.592 | 4.047 | 1.66672 / 48.3 | element 4 |
| 8 | 548.047 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -548.047 | 4.047 | 1.66672 / 48.3 | element 5 |
| 11 | -83.592 | 2.537 | air |  |
| 12 | -44.192 | 2.465 | 1.65332 / 39.72 | element 6 |
| 13 | 395.437 | 4.571 | air |  |
| 14 | 1670.787 | 13.959 | 1.77249 / 49.6 | element 7 |
| 15 | -57.407 | d15 | air |  |
| 16 | -703.432 | 3.5 | 1.56732 / 42.82 | element 8 |
| 17 | 285.098 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 187.4 | mm | 0.75 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 215.1 | mm | 0.86 | printed | Table 3 in text.md |
| magnification_1 | magnification | position 1 | -0.5 |  | 0.004 | printed | Table 3 in text.md |
| magnification_2 | magnification | position 2 | -0.64 |  | 0.004 | printed | Table 3 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | Table 3 in text.md |
| magnification_4 | magnification | position 4 | -1.563 |  | 0.004 | printed | Table 3 in text.md |
| magnification_5 | magnification | position 5 | -2 |  | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications, but not the object distance. It was calculated so that the
  magnification is as printed. The distance between object and image then stays the same at all
  positions, as the patent says.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

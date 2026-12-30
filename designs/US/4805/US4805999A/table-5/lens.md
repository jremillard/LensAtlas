# Zoom lens for a copying machine, 8 elements, magnification 0.64 to 1.414, f/6.3

- lens: US4805999A/table-5
- source: US4805999A
- example: Table 5 in text.md
- type: copying zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 203.32 to 215.29
- f_number: 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification lens
system with constant object-image distance". It has 8 elements with spherical surfaces only. The
focal length is 203.32 to 215.29 mm at f/6.3. The table gives 4 positions.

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
| 1 | 203.32 | -0.64 | 488.78 | 5.808 | 6.192 | 4.284 | 7.716 | 298.0116 |
| 2 | 207.93 | -0.707 | 468.232 | 3.55 | 8.45 | 6.955 | 5.045 | 318.6065 |
| 3 | 215.29 | -1 | 393.396 | 0.5 | 11.5 | 11.5 | 0.5 | 393.3958 |
| 4 | 207.93 | -1.414 | 318.651 | 5.045 | 6.955 | 8.45 | 3.55 | 468.143 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.217 | 3.5 | 1.57501 / 41.51 | element 1 |
| 2 | 141.905 | d2 | air |  |
| 3 | 46.092 | 9 | 1.744 / 44.93 | element 2 |
| 4 | 152.526 | 2.5 | air |  |
| 5 | 159.199 | 3 | 1.62588 / 35.74 | element 3 |
| 6 | 35.811 | 2.8 | air |  |
| 7 | 59.139 | 4.8 | 1.67003 / 47.15 | element 4 |
| 8 | 117.709 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -117.709 | 4.8 | 1.67003 / 47.15 | element 5 |
| 11 | -59.139 | 2.8 | air |  |
| 12 | -35.811 | 3 | 1.62588 / 35.74 | element 6 |
| 13 | -159.199 | 2.5 | air |  |
| 14 | -152.526 | 9 | 1.744 / 44.93 | element 7 |
| 15 | -46.092 | d15 | air |  |
| 16 | -141.905 | 3.5 | 1.57501 / 41.51 | element 8 |
| 17 | -297.217 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.64 |  | 0.004 | printed | Table 5 in text.md |
| magnification_2 | magnification | position 2 | -0.707 |  | 0.004 | printed | Table 5 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | Table 5 in text.md |
| magnification_4 | magnification | position 4 | -1.414 |  | 0.004 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications, but not the object distance. It was calculated so that the
  magnification is as printed. The distance between object and image then stays the same at all
  positions, as the patent says.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

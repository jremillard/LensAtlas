# Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/8

- lens: US4805999A/table-2
- source: US4805999A
- example: Table 2 in text.md
- type: copying zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 188.08 to 215
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification lens
system with constant object-image distance". It has 8 elements with spherical surfaces only. The
focal length is 188.08 to 215 mm at f/8. The table gives 5 positions.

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
| 1 | 188.1 | -0.5 | 525.502 | 12.232 | 7.768 | 4.897 | 15.103 | 238.4134 |
| 2 | 207.73 | -0.707 | 456.767 | 4.234 | 15.766 | 14.27 | 5.73 | 307.1437 |
| 3 | 215 | -1 | 381.957 | 2 | 18 | 18 | 2 | 381.9561 |
| 4 | 207.73 | -1.414 | 307.188 | 5.73 | 14.27 | 15.766 | 4.234 | 456.6783 |
| 5 | 188.08 | -2 | 238.413 | 15.103 | 4.897 | 7.768 | 12.232 | 525.5038 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1632.519 | 3.463 | 1.58144 / 40.89 | element 1 |
| 2 | 238.107 | d2 | air |  |
| 3 | 44.4 | 10 | 1.744 / 44.93 | element 2 |
| 4 | 141.792 | 2.5 | air |  |
| 5 | 223.222 | 3.03 | 1.62588 / 35.74 | element 3 |
| 6 | 35.949 | 3.169 | air |  |
| 7 | 69.437 | 4.762 | 1.67003 / 47.15 | element 4 |
| 8 | 267.275 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -267.275 | 4.762 | 1.67003 / 47.15 | element 5 |
| 11 | -69.437 | 3.169 | air |  |
| 12 | -35.949 | 3.03 | 1.62588 / 35.74 | element 6 |
| 13 | -223.222 | 2.5 | air |  |
| 14 | -141.792 | 10 | 1.744 / 44.93 | element 7 |
| 15 | -44.4 | d15 | air |  |
| 16 | -238.107 | 3.463 | 1.58144 / 40.89 | element 8 |
| 17 | 1632.519 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.1 | mm | 0.752 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | Table 2 in text.md |
| magnification_1 | magnification | position 1 | -0.5 |  | 0.004 | printed | Table 2 in text.md |
| magnification_2 | magnification | position 2 | -0.707 |  | 0.004 | printed | Table 2 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | Table 2 in text.md |
| magnification_4 | magnification | position 4 | -1.414 |  | 0.004 | printed | Table 2 in text.md |
| magnification_5 | magnification | position 5 | -2 |  | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications, but not the object distance. It was calculated so that the
  magnification is as printed. The distance between object and image then stays the same at all
  positions, as the patent says.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

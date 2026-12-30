# Zoom lens for a copying machine, 8 elements, magnification 0.64 to 1.414, f/8

- lens: US4805999A/table-4
- source: US4805999A
- example: Table 4 in text.md
- type: copying zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 203.1 to 215.2
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification lens
system with constant object-image distance". It has 8 elements with spherical surfaces only. The
focal length is 203.1 to 215.2 mm at f/8. The table gives 4 positions.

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
| 1 | 203.1 | -0.64 | 486.277 | 8.413 | 5.587 | 3.683 | 10.317 | 295.8273 |
| 2 | 207.79 | -0.707 | 465.779 | 5.92 | 8.08 | 6.587 | 7.413 | 316.3701 |
| 3 | 215.2 | -1 | 391.052 | 2.5 | 11.5 | 11.5 | 2.5 | 391.052 |
| 4 | 207.79 | -1.414 | 316.414 | 7.413 | 6.587 | 8.08 | 5.92 | 465.6911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 368.937 | 3.5 | 1.57501 / 41.51 | element 1 |
| 2 | 165.681 | d2 | air |  |
| 3 | 48.629 | 10 | 1.744 / 44.93 | element 2 |
| 4 | 179.999 | 2.5 | air |  |
| 5 | 187.562 | 3 | 1.62588 / 35.74 | element 3 |
| 6 | 37.475 | 2.5 | air |  |
| 7 | 62.204 | 4.8 | 1.67003 / 47.15 | element 4 |
| 8 | 123.945 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -123.945 | 4.8 | 1.67003 / 47.15 | element 5 |
| 11 | -62.204 | 2.5 | air |  |
| 12 | -37.475 | 3 | 1.62588 / 35.74 | element 6 |
| 13 | -187.562 | 2.5 | air |  |
| 14 | -179.999 | 10 | 1.744 / 44.93 | element 7 |
| 15 | -48.629 | d15 | air |  |
| 16 | -165.681 | 3.5 | 1.57501 / 41.51 | element 8 |
| 17 | -368.937 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203.1 | mm | 0.812 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 215.2 | mm | 0.861 | printed | Table 4 in text.md |
| magnification_1 | magnification | position 1 | -0.64 |  | 0.004 | printed | Table 4 in text.md |
| magnification_2 | magnification | position 2 | -0.707 |  | 0.004 | printed | Table 4 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | Table 4 in text.md |
| magnification_4 | magnification | position 4 | -1.414 |  | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications, but not the object distance. It was calculated so that the
  magnification is as printed. The distance between object and image then stays the same at all
  positions, as the patent says.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

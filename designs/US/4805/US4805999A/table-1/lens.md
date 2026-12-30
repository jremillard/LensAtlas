# Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/6.3

- lens: US4805999A/table-1
- source: US4805999A
- example: Table 1 in text.md
- type: copying zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 187.5 to 215.1
- f_number: 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable magnification lens
system with constant object-image distance". It has 8 elements with spherical surfaces only. The
focal length is 187.5 to 215.1 mm at f/6.3. The table gives 5 positions.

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
| 1 | 187.5 | -0.5 | 519.322 | 10.945 | 9.055 | 6.195 | 13.805 | 233.2733 |
| 2 | 207.61 | -0.707 | 451.028 | 2.794 | 17.206 | 15.711 | 4.284 | 301.5856 |
| 3 | 215.1 | -1 | 376.297 | 0.5 | 19.5 | 19.5 | 0.5 | 376.2964 |
| 4 | 207.6 | -1.414 | 301.617 | 4.289 | 15.711 | 17.206 | 2.794 | 450.9312 |
| 5 | 187.5 | -2 | 233.273 | 13.805 | 6.195 | 9.055 | 10.945 | 519.3231 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -214.792 | 3.516 | 1.57501 / 41.51 | element 1 |
| 2 | 4704.773 | d2 | air |  |
| 3 | 57.788 | 13.431 | 1.744 / 44.93 | element 2 |
| 4 | -430.213 | 4.033 | air |  |
| 5 | -230.859 | 2.979 | 1.62004 / 36.3 | element 3 |
| 6 | 44.928 | 2.448 | air |  |
| 7 | 94.978 | 5.168 | 1.66892 / 45.01 | element 4 |
| 8 | 802.529 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -802.529 | 5.168 | 1.66892 / 45.01 | element 5 |
| 11 | -94.978 | 2.448 | air |  |
| 12 | -44.928 | 2.979 | 1.62004 / 36.3 | element 6 |
| 13 | 230.859 | 4.033 | air |  |
| 14 | 430.213 | 13.431 | 1.744 / 44.93 | element 7 |
| 15 | -57.788 | d15 | air |  |
| 16 | -4704.773 | 3.516 | 1.57501 / 41.51 | element 8 |
| 17 | 214.792 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 187.5 | mm | 0.75 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 215.1 | mm | 0.86 | printed | Table 1 in text.md |
| magnification_1 | magnification | position 1 | -0.5 |  | 0.004 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.707 |  | 0.004 | printed | Table 1 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.004 | printed | Table 1 in text.md |
| magnification_4 | magnification | position 4 | -1.414 |  | 0.004 | printed | Table 1 in text.md |
| magnification_5 | magnification | position 5 | -2 |  | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications, but not the object distance. It was calculated so that the
  magnification is as printed. The distance between object and image then stays the same at all
  positions, as the patent says.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

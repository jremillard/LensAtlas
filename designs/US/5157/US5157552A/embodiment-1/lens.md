# Reproduction lens, 9 elements, 30.2 to 70.004 mm, f/7

- lens: US5157552A/embodiment-1
- source: US5157552A
- example: Table 1, Embodiment 1 in text.md
- type: reproduction lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.2 to 70.004
- f_number: 7
- magnification: -2.1 to -0.6
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system for a limited
conjugate distance". It has 9 elements with spherical surfaces only. The focal length is 30.2 to
70.004 mm at f/7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d6 | d10 | d18 |
|---|---|---|---|---|---|---|
| 1 | 30.2 | 30.5467 | 7 | 18 | 2.5 | 69.099 |
| 2 | 49.845 | 30.5467 | 7 | 28.099 | 13.961 | 47.5347 |
| 3 | 70.004 | 30.5467 | 7 | 15.731 | 40.702 | 33.16044 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72 | 1 | 1.84666 / 23.82 | element 1 |
| 2 | 24.311 | 1 | air |  |
| 3 | 25.169 | 3.2 | 1.5168 / 64.2 | element 2 |
| 4 | -68.396 | 0.12 | air |  |
| 5 | 76.939 | 3 | 1.5168 / 64.2 | element 3 |
| 6 | -33.858 | d6 | air |  |
| 7 | -32.474 | 1 | 1.67003 / 47.15 | element 4 |
| 8 | 22.14 | 0.5 | air |  |
| 9 | 23.953 | 2 | 1.7552 / 27.15 | element 5 |
| 10 | 146.58 | d10 | air |  |
| 11 | 41.112 | 1.8 | 1.713 / 53.93 | element 6 |
| 12 | -104.579 | 0.1 | air |  |
| 13 | 16.92 | 1.93 | 1.67 / 57.07 | element 7 |
| 14 | 32.034 | 1 | air |  |
| 15 | 19.5 | 2.5 | 1.84666 / 23.82 | element 8 |
| 16 | 10.872 | 0.7 | air |  |
| 17 | 14.962 | 1.87 | 1.5168 / 64.2 | element 9 |
| 18 | 28.99 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.2 | mm | 0.121 | printed | Table 1, Embodiment 1 in text.md |
| magnification_1 | magnification | position 1 | -2.1 |  | 0.006 | printed | Table 1 in text.md |
| image_1 | image distance from the last surface | position 1 | 69.092 | mm | 0.05 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -1.2 |  | 0.006 | printed | Table 1 in text.md |
| image_2 | image distance from the last surface | position 2 | 47.533 | mm | 0.05 | printed | Table 1 in text.md |
| magnification_3 | magnification | position 3 | -0.6 |  | 0.006 | printed | Table 1 in text.md |
| image_3 | image distance from the last surface | position 3 | 33.16 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the object stands in the front focus of the first lens group; the object
  distances here are calculated from that. The printed magnifications then come out.
- The aperture number is printed as F_NO = -7.0; it is that of the image side, as entered here it
  only sets the size of the bundle.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens with rear attachment, 15 elements, 103.2 mm, f/2.8

- lens: US4340279A/example-3-with-master-lens
- source: US4340279A
- example: EXAMPLE 3 behind the master lens in text.md
- type: camera lens with rear attachment
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 103.2
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A rear attachment by Canon that doubles the focal length of a 50 mm standard lens. The front
principal plane of the attachment lies far forward, so that it can stand 1 mm behind the lens. The
table of the patent is joined here with its master lens, f/1.4 and 51.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.507 | 6.6 | 1.62041 / 60.3 | element 1 |
| 2 | 188.701 | 0.15 | air |  |
| 3 | 26.228 | 4.49 | 1.6935 / 53.2 | element 2 |
| 4 | 46.022 | 0.72 | air |  |
| 5 | 59.856 | 4.49 | 1.58215 / 42.1 | element 3 |
| 6 | 14.933 | 16.82 | air |  |
| 7 | -15.0878 | 1.03 | 1.7552 / 27.5 | element 4 |
| 8 | 763.68 | 5.99 | 1.6935 / 53.2 | element 5 |
| 9 | -24.804 | 0.15 | air |  |
| 10 | -74.82 | 4.59 | 1.8061 / 40.9 | element 6 |
| 11 | -25.8206 | 0.15 | air |  |
| 12 | 107.328 | 3.1 | 1.6935 / 53.2 | element 7 |
| 13 | -133.878 | 1 | air |  |
| 14 | 57.991 | 1.3 | 1.6968 / 55.5 | element 8 |
| 15 | 17.663 | 1.57 | air |  |
| 16 | 25.897 | 6.6 | 1.5927 / 35.3 | element 9 |
| 17 | -38.287 | 3.14 | air |  |
| 18 | -35.898 | 1.5 | 1.7859 / 44.2 | element 10 |
| 19 | 23.873 | 6 | 1.56732 / 42.8 | element 11 |
| 20 | -32.077 | 1.5 | 1.8061 / 40.9 | element 12 |
| 21 | 81.497 | 5 | 1.56732 / 42.8 | element 13 |
| 22 | 433.12 | 2.67 | air |  |
| 23 | 272.089 | 9.9 | 1.51633 / 64.1 | element 14 |
| 24 | -21.501 | 0.15 | air |  |
| 25 | -111.406 | 1.5 | 1.8061 / 40.9 | element 15 |
| 26 | 135.806 | 40.0822 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.2 | mm | 0.413 | printed | EXAMPLE 3 behind the master lens in text.md |
| f_att | focal length of the attachment | surfaces 14 to 26 | -76.872 | mm | 0.3 | printed | (38) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 13 are the master lens, the others the attachment. The space of 1 mm between them is
  printed.
- The focal length 103.2 mm and f/2.8 follow from the printed magnification factor 2.
- The table was read by an AI from the text of the patent and traced before it was taken.

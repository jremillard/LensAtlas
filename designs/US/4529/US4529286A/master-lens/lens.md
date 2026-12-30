# Camera lens, 6 elements, 50 mm, f/1.8

- lens: US4529286A/master-lens
- source: US4529286A
- example: the numerical data, surfaces 1 to 11 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Attachment lens system for single-lens
reflex cameras". It has 6 elements with spherical surfaces only. The focal length is 50 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.79 | 4.5 | 1.78472 / 25.68 | element 1 |
| 2 | 130.283 | 0.15 | air |  |
| 3 | 21.458 | 6.59 | 1.60311 / 60.7 | element 2 |
| 4 | 349.306 | 1.3 | 1.78472 / 25.71 | element 3 |
| 5 | 14.989 | 6.6 | air |  |
| 6 | infinity | 6.4 | air |  |
| 7 | -15.134 | 1.65 | 1.72875 / 28.46 | element 4 |
| 8 | -490.538 | 5.6 | 1.8061 / 40.95 | element 5 |
| 9 | -20.316 | 0.15 | air |  |
| 10 | 246.577 | 3.23 | 1.8061 / 40.95 | element 6 |
| 11 | -48.6843 | 37.89184 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 2 | printed | the numerical data, surfaces 1 to 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls it a lens system of 50 mm and f/1.8. The table gives 51.88 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 6 elements, 50 mm, f/1.8

- lens: US11520120B2/example-1-camera-lens
- source: US11520120B2
- example: Example 1, lens apparatus 300, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus and
accessory apparatus including the same". It has 6 elements with spherical surfaces only. The focal
length is 50 mm at f/1.8. It makes the first image in a camera that takes twelve pictures in
different colors at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.66 | 3.5 | 1.744 / 44.8 | element 1 |
| 2 | 239.14 | 0.15 | air |  |
| 3 | 20.62 | 3.5 | 1.744 / 44.8 | element 2 |
| 4 | 33.19 | 2.89 | air |  |
| 5 | 66.68 | 1.5 | 1.673 / 32.1 | element 3 |
| 6 | 16.18 | 7.05 | air |  |
| 7 | infinity | 4.47 | air | stop |
| 8 | -17.61 | 1 | 1.699 / 30.1 | element 4 |
| 9 | 46.5 | 6 | 1.744 / 44.8 | element 5 |
| 10 | -22.9 | 0.15 | air |  |
| 11 | 82.97 | 3.6 | 1.744 / 44.8 | element 6 |
| 12 | -57.56 | 39.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | table of example 1 and paragraph (45) in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.9 | mm | 0.2 | printed | table of example 1 and paragraph (45) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length and the F-number stand in the text of the first embodiment, not in the table.
  Examples 2 and 3 use the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

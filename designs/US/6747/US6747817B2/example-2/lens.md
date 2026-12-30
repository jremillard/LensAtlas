# Macro lens, 11 elements, 51.009 mm, f/1.83

- lens: US6747817B2/example-2
- source: US6747817B2
- example: Example 2 in text.md
- type: macro lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.009
- f_number: 1.83
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Olympus Corporation from the patent "Macro lens, and camera comprising the same". It
has 11 elements with spherical surfaces only. The focal length is 51.009 mm at f/1.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 11.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.941 | 2 | 1.64769 / 33.79 | element 1 |
| 2 | -70.445 | 1.4 | air |  |
| 3 | -910.133 | 3.99 | 1.7725 / 49.6 | element 2 |
| 4 | -51.742 | 0.1 | air |  |
| 5 | 43.701 | 4.34 | 1.72916 / 54.68 | element 3 |
| 6 | 3929264.108 | 0.1 | air |  |
| 7 | 24.021 | 2.8 | 1.52249 / 59.84 | element 4 |
| 8 | 28.431 | 5.16 | air |  |
| 9 | -861.896 | 1.3 | 1.59551 / 39.24 | element 5 |
| 10 | 19.55 | 3.31 | air |  |
| 11 | infinity | 5.78 | air | stop |
| 12 | -20.465 | 1.35 | 1.58144 / 40.75 | element 6 |
| 13 | 99.536 | 0.91 | air |  |
| 14 | -257.77 | 4.5 | 1.497 / 81.54 | element 7 |
| 15 | -28.944 | 0.3 | air |  |
| 16 | 53.287 | 6.17 | 1.7725 / 49.6 | element 8 |
| 17 | -59.475 | 0.5 | air |  |
| 18 | -17636653.385 | 1.38 | 1.51742 / 52.43 | element 9 |
| 19 | 36.329 | 1.73 | air |  |
| 20 | 96.18 | 1.68 | 1.76182 / 26.52 | element 10 |
| 21 | 40.845 | 4.86 | 1.741 / 52.64 | element 11 |
| 22 | -53.026 | 35.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.009 | mm | 0.204 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 35.06 | mm | 0.306054 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Macro lens. The table has the setting for an object at infinity. At a magnification of -0.1 the
  spaces after surfaces 17 and 22 are 1.71 and 39.46, at -0.52 they are 6.79 and 58.75.
- Radius 10 is printed as "19550" and taken as 19.550, the decimal point is lost. With it the focal
  length and the image distance follow within 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

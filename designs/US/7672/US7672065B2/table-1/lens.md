# Projection lens, 13 elements, 16.01 mm, f/2.29

- lens: US7672065B2/table-1
- source: US7672065B2
- example: Table 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.01
- f_number: 2.29
- half_field_deg: 32.885
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
16.01 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.885 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.626 | 1.26 | 1.834 / 37.34 | element 1 |
| 2 | 14.328 | 5.49 | air |  |
| 3 | -3101.631 | 2.72 | 1.80518 / 25.46 | element 2 |
| 4 | -39.554 | 0.1 | air |  |
| 5 | -151.432 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 16.692 | 4.78 | air |  |
| 7 | -30.843 | 1.98 | 1.80518 / 25.46 | element 4 |
| 8 | 25.148 | 6.9 | 1.62004 / 36.3 | element 5 |
| 9 | -28.414 | 0.2 | air |  |
| 10 | 374.69 | 3.7 | 1.80518 / 25.46 | element 6 |
| 11 | -41.814 | 3.31 | air |  |
| 12 | -19.502 | 3.45 | 1.497 / 81.61 | element 7 |
| 13 | -17.172 | 38.25 | air |  |
| 14 | -97.056 | 3.77 | 1.497 / 81.61 | element 8 |
| 15 | -20.546 | 2.34 | air |  |
| 16 | -17.176 | 1.42 | 1.7725 / 49.62 | element 9 |
| 17 | -34.956 | 0.22 | air |  |
| 18 | 108.474 | 5.11 | 1.497 / 81.61 | element 10 |
| 19 | -25.737 | 0.2 | air |  |
| 20 | 36.34 | 1.2 | 1.834 / 37.34 | element 11 |
| 21 | 16.707 | 7.01 | 1.48749 / 70.45 | element 12 |
| 22 | -499.119 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6280478 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.01 | mm | 0.064 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.

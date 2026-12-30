# Projection lens, 15 elements, 15.93 mm, f/2.29

- lens: US7619833B2/table-4
- source: US7619833B2
- example: Table 4 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 32.985
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 15 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.985 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.024 | 2.83 | 1.834 / 37.34 | element 1 |
| 2 | 255.876 | 1.03 | air |  |
| 3 | 43.945 | 1.2 | 1.834 / 37.34 | element 2 |
| 4 | 11.828 | 4.86 | air |  |
| 5 | 1123.533 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 22.145 | 3.57 | air |  |
| 7 | -30.726 | 1.53 | 1.834 / 37.34 | element 4 |
| 8 | 91.987 | 5.93 | 1.6727 / 32.17 | element 5 |
| 9 | -24.554 | 0.2 | air |  |
| 10 | 491.147 | 4.61 | 1.8042 / 46.5 | element 6 |
| 11 | -42.678 | 6.13 | air |  |
| 12 | -21.826 | 3.16 | 1.497 / 81.61 | element 7 |
| 13 | -18.064 | 27.91 | air |  |
| 14 | -109.522 | 3.33 | 1.497 / 81.61 | element 8 |
| 15 | -23.604 | 0.2 | air |  |
| 16 | -109.738 | 2.18 | 1.8061 / 33.27 | element 9 |
| 17 | -41.717 | 2.38 | air |  |
| 18 | -18.823 | 1 | 1.834 / 37.34 | element 10 |
| 19 | 20.298 | 5.57 | 1.6727 / 32.17 | element 11 |
| 20 | -67.695 | 0.2 | air |  |
| 21 | 43.965 | 6.47 | 1.497 / 81.61 | element 12 |
| 22 | -23.153 | 0.2 | air |  |
| 23 | 41.966 | 1.2 | 1.834 / 37.34 | element 13 |
| 24 | 16.723 | 7.39 | 1.48749 / 70.45 | element 14 |
| 25 | -151.455 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.6203419 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.

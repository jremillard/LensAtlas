# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-2
- source: US7623304B2
- example: Table 2 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33.005
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.792 | 1.2 | 1.8061 / 33.27 | element 1 |
| 2 | 13.829 | 5.81 | air |  |
| 3 | -4285.119 | 3.35 | 1.69895 / 30.05 | element 2 |
| 4 | -42.912 | 0.2 | air |  |
| 5 | 294.832 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 17.116 | 2.66 | air |  |
| 7 | 300.909 | 1.2 | 1.713 / 53.93 | element 4 |
| 8 | 29.861 | 6.66 | air |  |
| 9 | 490.737 | 3.86 | 1.6968 / 55.48 | element 5 |
| 10 | -31.639 | 2.48 | air |  |
| 11 | -17.611 | 3.53 | 1.48749 / 70.45 | element 6 |
| 12 | -15.388 | 0.7 | air |  |
| 13 | 49.513 | 3.3 | 1.76182 / 26.61 | element 7 |
| 14 | 219.927 | 22.1 | air |  |
| 15 | -40.384 | 3.46 | 1.8061 / 40.73 | element 8 |
| 16 | 33.158 | 0.5 | air |  |
| 17 | 45.861 | 4.28 | 1.48749 / 70.45 | element 9 |
| 18 | -27.318 | 6.59 | air |  |
| 19 | 35.756 | 5.75 | 1.48749 / 70.45 | element 10 |
| 20 | -33.958 | 0.2 | air |  |
| 21 | 41.922 | 1.2 | 1.834 / 37.35 | element 11 |
| 22 | 16.18 | 7.05 | 1.48749 / 70.45 | element 12 |
| 23 | -114.691 | 34 | air |  |
| 24 | -100 | 3 | 1.78472 / 25.72 | element 13 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6261261 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.

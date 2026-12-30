# Projection lens, 13 elements, 15.94 mm, f/2.29

- lens: US7623304B2/table-5
- source: US7623304B2
- example: Table 5 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.94
- f_number: 2.29
- half_field_deg: 32.995
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.94 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.892 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.162 | 5.36 | air |  |
| 3 | 151.828 | 3.54 | 1.8061 / 33.27 | element 2 |
| 4 | -52.071 | 0.2 | air |  |
| 5 | -300.841 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 15.61 | 2.86 | air |  |
| 7 | 170.104 | 1.2 | 1.6727 / 32.17 | element 4 |
| 8 | 28.433 | 5.83 | air |  |
| 9 | 241.256 | 7 | 1.58144 / 40.89 | element 5 |
| 10 | -29.141 | 2.18 | air |  |
| 11 | -17.996 | 4.4 | 1.5168 / 64.2 | element 6 |
| 12 | -16.164 | 0.2 | air |  |
| 13 | 71.631 | 3.5 | 1.84666 / 23.78 | element 7 |
| 14 | 2010.855 | 22.67 | air |  |
| 15 | -45.206 | 1.2 | 1.835 / 42.98 | element 8 |
| 16 | 22.346 | 5.07 | 1.5168 / 64.2 | element 9 |
| 17 | -29.496 | 7.66 | air |  |
| 18 | 41.067 | 7.5 | 1.5168 / 64.2 | element 10 |
| 19 | -31.77 | 0.2 | air |  |
| 20 | 51.811 | 1.2 | 1.8061 / 33.27 | element 11 |
| 21 | 16.282 | 7 | 1.5168 / 64.2 | element 12 |
| 22 | -125.813 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6463595 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.94 | mm | 0.0638 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.

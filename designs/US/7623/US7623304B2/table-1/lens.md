# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-1
- source: US7623304B2
- example: Table 1 in text.md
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
| 1 | 23.316 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 13.619 | 5.54 | air |  |
| 3 | 135.368 | 3.58 | 1.68893 / 31.16 | element 2 |
| 4 | -50.772 | 0.2 | air |  |
| 5 | 320.245 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 16.495 | 2.68 | air |  |
| 7 | 250.281 | 1.2 | 1.834 / 37.35 | element 4 |
| 8 | 30.699 | 6.86 | air |  |
| 9 | 362.91 | 3.71 | 1.63854 / 55.43 | element 5 |
| 10 | -34.26 | 2.68 | air |  |
| 11 | -17.44 | 3.65 | 1.48749 / 70.45 | element 6 |
| 12 | -15.159 | 8.5 | air |  |
| 13 | 50.374 | 3.3 | 1.84666 / 23.78 | element 7 |
| 14 | -629.486 | 17.53 | air |  |
| 15 | -41.231 | 3.2 | 1.834 / 37.35 | element 8 |
| 16 | 33.695 | 0.79 | air |  |
| 17 | 73.862 | 3.79 | 1.48749 / 70.45 | element 9 |
| 18 | -28.852 | 7.22 | air |  |
| 19 | 38.041 | 5.7 | 1.497 / 81.61 | element 10 |
| 20 | -32.767 | 0.2 | air |  |
| 21 | 46.641 | 1.2 | 1.8061 / 33.27 | element 11 |
| 22 | 16.594 | 7.02 | 1.48749 / 70.45 | element 12 |
| 23 | -105.802 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6325289 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens, 14 elements, 15.93 mm, f/2.29

- lens: US7486450B2/table-4
- source: US7486450B2
- example: Table 4 in text.md
- type: projection lens
- elements: 14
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
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.769 | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | -1614.044 | 0.29 | air |  |
| 3 | 26.752 | 1.66 | 1.8042 / 46.5 | element 2 |
| 4 | 12.765 | 3.65 | air |  |
| 5 | 68.006 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 15.268 | 3.66 | air |  |
| 7 | -48.194 | 1.2 | 1.8042 / 46.5 | element 4 |
| 8 | 34.131 | 7.68 | 1.69895 / 30.05 | element 5 |
| 9 | -21.387 | 1.39 | air |  |
| 10 | -14.551 | 3 | 1.80518 / 25.46 | element 6 |
| 11 | -23.922 | 1.63 | air |  |
| 12 | -45.447 | 4.89 | 1.702 / 40.2 | element 7 |
| 13 | -21.75 | 27.56 | air |  |
| 14 | -232.786 | 5.2 | 1.5176 / 63.5 | element 8 |
| 15 | -27.179 | 1.76 | air |  |
| 16 | 131.09 | 5.03 | 1.48749 / 70.45 | element 9 |
| 17 | -19.074 | 6.04 | 1.8045 / 39.64 | element 10 |
| 18 | 65.793 | 0.51 | air |  |
| 19 | 41.955 | 6.71 | 1.6223 / 53.17 | element 11 |
| 20 | -35.659 | 0.54 | air |  |
| 21 | 41.197 | 1.4 | 1.8042 / 46.5 | element 12 |
| 22 | 16.305 | 6.14 | 1.5168 / 64.2 | element 13 |
| 23 | -319.835 | 34 | air |  |
| 24 | -100 | 3 | 1.76182 / 26.61 | element 14 |
| 25 | -44 | 0.66 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6495863 | air | to the image |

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

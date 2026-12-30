# Zoom projection lens with light entering at the stop, 77-55 mm, F/2.7

- lens: US6188524B1/example-1
- source: US6188524B1
- example: Example 1, table 1 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector with reflecting liquid crystal panels, by Minolta. A small mirror at the stop
lets the light for the panels in from the side. A prism behind the lens joins the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d6 | d13 | d18 |
|---|---|---|---|---|---|
| 1 | 77 | 2.7 | 6.75 | 17 | 4 |
| 2 | 55 | 2.7 | 48.68 | 4.76 | 5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.1673 | 4 | 1.69680/56.47 |  |
| 2 | 67.1944 | 13 | air |  |
| 3 | 234.1997 | 4 | 1.69680/56.47 |  |
| 4 | 105.23 | 19 | air |  |
| 5 | -82.316 | 9 | 1.70055/30.11 |  |
| 6 | -85.6898 | d6 | air |  |
| 7 | -80.9363 | 4 | 1.84666/23.82 |  |
| 8 | -499.478 | 10 | 1.62041/60.29 |  |
| 9 | -84.7652 | 0.3 | air |  |
| 10 | 174.3083 | 12 | 1.69680/56.47 |  |
| 11 | -147.1164 | 0.3 | air |  |
| 12 | 73.798 | 10 | 1.69680/56.47 |  |
| 13 | 332.9881 | d13 | air |  |
| 14 | -284.6594 | 6 | 1.51823/58.96 |  |
| 15 | 130.8368 | 3 | air |  |
| 16 | 55.6344 | 8 | 1.77551/37.90 |  |
| 17 | -503.289 | 3 | 1.51680/64.20 |  |
| 18 | 37.5399 | d18 | air |  |
| 19 | infinity | 40 | air | stop |
| 20 | -34.7289 | 4 | 1.80518/25.43 |  |
| 21 | 100.3798 | 16 | 1.62041/60.29 |  |
| 22 | -49.8925 | 0.3 | air |  |
| 23 | 394.3544 | 9 | 1.62041/60.29 |  |
| 24 | -107.4446 | 0.3 | air |  |
| 25 | 76.4736 | 10 | 1.62041/60.29 |  |
| 26 | infinity | 39.2 | 1.51680/64.20 |  |
| 27 | infinity | 13.57 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial image from the last surface | position 1 | 13.57 | mm | 0.06 | printed | Table 1 |
| bf_2 | paraxial image from the last surface | position 2 | 13.57 | mm | 0.06 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 75.65 and 54.10 mm, both 1.7 % less than the printed 77.0 and 55.0.
  Yet the picture of the screen at 3000 mm lies on the panel within 0.03 mm at both positions, so
  the table is right and the printed focal lengths are rounded or belong to another version. They
  are not compared.
- Field: the greatest height of the picture on the panel is 20.9 mm (Ymax).
- The table was read by an AI from the text of the patent and traced before it was taken.

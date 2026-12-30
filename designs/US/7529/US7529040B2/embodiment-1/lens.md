# Projection lens, 9 elements, 57 mm, f/2.5

- lens: US7529040B2/embodiment-1
- source: US7529040B2
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57
- f_number: 2.5
- half_field_deg: 17.55
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Schneider Kreuznach for a projector. The rows run from the screen side to the
display. It has 9 elements with spherical surfaces only. The focal length is 57 mm at f/2.5, with a
half field of 17.55 degrees. The last block of glass stands for the prism and the cover glass of the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.573 | 7.4 | 1.8052 / 25.4 | element 1 |
| 2 | 60.054 | 19.873 | air |  |
| 3 | -86.116 | 6.198 | 1.7292 / 54.5 | element 2 |
| 4 | 214.588 | 5.812 | air |  |
| 5 | -159.767 | 25 | 1.7174 / 29.5 | element 3 |
| 6 | -97.046 | 1.422 | air |  |
| 7 | 233.759 | 19 | 1.7292 / 54.5 | element 4 |
| 8 | -110.662 | 133.385 | air |  |
| 9 | infinity | 34.694 | air | stop |
| 10 | 119.584 | 11.3 | 1.8061 / 40.6 | element 5 |
| 11 | 52.245 | 3.364 | air |  |
| 12 | 192.641 | 7.5 | 1.5168 / 64.2 | element 6 |
| 13 | -65.831 | 12.288 | air |  |
| 14 | -37.013 | 5 | 1.5827 / 46.6 | element 7 |
| 15 | 293.564 | 15.6 | 1.497 / 81.6 | element 8 |
| 16 | -48.182 | 0.2 | air |  |
| 17 | 181.597 | 15 | 1.497 / 81.6 | element 9 |
| 18 | -65.785 | 17 | air |  |
| 19 | infinity | 116.5 | 1.5168 / 64.2 | glass block or cover glass |
| 20 | infinity | 3 | 1.5085 / 61.2 | glass block or cover glass |
| 21 | infinity | 0.3770602 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57 | mm | 0.228 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced with a screen far away. The printed last space of 0.507 mm fits a screen about
  25 m away.
- The claims print the same table without the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.

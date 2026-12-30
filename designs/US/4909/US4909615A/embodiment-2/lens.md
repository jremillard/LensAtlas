# Projection zoom lens for microfilm, 32.4 to 45 mm, F/5, 8 lenses

- lens: US4909615A/embodiment-2
- source: US4909615A
- example: Embodiment 2, table 2 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 32.4 to 45
- f_number: 5.0
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that throws microfilm onto the screen of a reader, by Minolta. The front group and the
back group move, and the aperture stop between them moves on its own path, so that the pupil on the
side of the film stays where it is. The condenser of the lamp (Köhler illumination) then doesn't
have to move. The table runs from the screen to the film. From the patent "Zoom lens system for use
in an image projecting apparatus with kohler illumination".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1316.5 from surface 1.
- Stop: surface 10.
- F-number 5 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d9 | d10 | d15 |
|---|---|---|---|
| 1 | 6 | 1 | 12.6 |
| 2 | 2.36 | 6.32 | 6.284 |
| 3 | 0.34 | 10.01 | 1.591 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.127 | 2.3 | 1.6676 / 42.0 |  |
| 2 | 730.156 | 2.5 | air |  |
| 3 | -18.973 | 2.65 | 1.6830 / 31.5 |  |
| 4 | 34.338 | 3.3 | air |  |
| 5 | 97.167 | 2.8 | 1.5688 / 56.0 |  |
| 6 | -16.729 | 0.4 | air |  |
| 7 | 32.699 | 1 | 1.6734 / 29.3 |  |
| 8 | 19.129 | 3.1 | 1.6031 / 60.7 |  |
| 9 | -71.296 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -25.223 | 2.4 | 1.8050 / 41.0 |  |
| 12 | 65.263 | 5.3 | air |  |
| 13 | 590.702 | 1.2 | 1.7200 / 52.1 |  |
| 14 | 35.602 | 2.5 | 1.6660 / 48.0 |  |
| 15 | 214.217 | d15 | air |  |
| 16 | infinity | 3 | 1.52 | film holder, front |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45 | mm | 0.18 | printed | head of the table |
| f_2 | focal length | position 2 | 38.5 | mm | 0.154 | printed | head of the table |
| image_1 | paraxial image distance behind the front of the film holder | position 1, screen at 1316.5 mm | 3 | mm | 0.3 | printed | table: thickness of the film holder |
| image_2 | paraxial image distance behind the front of the film holder | position 2, screen at 1316.5 mm | 3 | mm | 0.3 | printed | table: thickness of the film holder |
| image_3 | paraxial image distance behind the front of the film holder | position 3, screen at 1316.5 mm | 3 | mm | 0.3 | printed | table: thickness of the film holder |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen distance of 1316.5 mm is the S1 of the text behind the table.
- The index of the film holder is not printed. It is taken as 1.52 here.
- The patent prints a focal length of 32.4 mm for the third position. The table gives 33.7 mm. The
  picture stays on the film at all three positions with the printed spaces, so the table is right
  and the printed focal length is not compared.
- The printed sums of the spaces (56.810, 51.798, 49.183) don't fit the table (52.05, 47.41, 44.39)
  either.
- The table was read by an AI from the text of the patent and traced before it was taken.

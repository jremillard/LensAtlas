# Projection zoom lens for microfilm, 26.2 to 46 mm, F/5.4, 8 lenses

- lens: US4909615A/embodiment-1
- source: US4909615A
- example: Embodiment 1, table 1 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.2 to 46
- f_number: 5.4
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
- Stop: surface 7.
- F-number 5.4 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d6 | d7 | d16 |
|---|---|---|---|
| 1 | 0.5 | 0.018 | 43.3 |
| 2 | 2.408 | 5.579 | 36.808 |
| 3 | 12.533 | 9.514 | 30.008 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 745.1 | 2.8 | 1.6700 / 39.2 |  |
| 2 | -88.5 | 0.1 | air |  |
| 3 | -226.3 | 1.3 | 1.7440 / 44.9 |  |
| 4 | 17.7 | 6.1 | air |  |
| 5 | 21.9 | 2.2 | 1.8052 / 25.4 |  |
| 6 | 32.8 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 27.2 | 3.1 | 1.5891 / 61.1 |  |
| 9 | -36.4 | 0.9 | 1.7006 / 30.1 |  |
| 10 | -85.9 | 0.07 | air |  |
| 11 | 18.3 | 2.2 | 1.7200 / 50.3 |  |
| 12 | 63.2 | 3.4 | air |  |
| 13 | -58 | 3 | 1.7006 / 30.1 |  |
| 14 | 14.6 | 2.4 | air |  |
| 15 | 171.8 | 2 | 1.7440 / 44.9 |  |
| 16 | -25.4 | d16 | air |  |
| 17 | infinity | 3 | 1.52 | film holder, front |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.184 | printed | head of the table |
| f_2 | focal length | position 2 | 36.5 | mm | 0.146 | printed | head of the table |
| f_3 | focal length | position 3 | 26.2 | mm | 0.3 | printed | head of the table |
| image_1 | paraxial image distance behind the front of the film holder | position 1, screen at 1316.5 mm | 3 | mm | 0.3 | printed | table: thickness of the film holder |
| image_2 | paraxial image distance behind the front of the film holder | position 2, screen at 1316.5 mm | 3 | mm | 0.3 | printed | table: thickness of the film holder |
| image_3 | paraxial image distance behind the front of the film holder | position 3, screen at 1316.5 mm | 3 | mm | 0.3 | printed | table: thickness of the film holder |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The screen distance of 1316.5 mm is the S1 of the text behind the table.
- The index of the film holder is not printed. It is taken as 1.52 here.
- The table was read by an AI from the text of the patent and traced before it was taken.

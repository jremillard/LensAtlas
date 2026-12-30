# Night vision objective, 8 elements, f/1.2

- lens: US4266848A/objective-fig-2
- source: US4266848A
- example: objective of FIG. 2, in text.md
- type: objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 25
- wavelength_um: 0.5461
- reading: AI

## Description

The front lens of night vision glasses, by Rodenstock. It images a field of 50 degrees onto the flat
front face of an image amplifier. It bends straight lines on purpose, by about 20 %; the eyepiece
behind the amplifier bends them back. The scale is a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.72 | 19.67 | 1.7918 / 25.87 |  |
| 2 | 406.77 | 0.44 | air |  |
| 3 | 61.08 | 25.35 | 1.8017 / 28.17 |  |
| 4 | -202.4 | 3.06 | 1.9276 / 21.34 |  |
| 5 | 38.54 | 18.14 | air |  |
| 6 | infinity | 6.56 | air | stop |
| 7 | -63.32 | 4.37 | 1.9276 / 21.34 |  |
| 8 | 205.34 | 13.33 | 1.7923 / 47.15 |  |
| 9 | -197.37 | 0.44 | air |  |
| 10 | 378.53 | 18.58 | 1.7923 / 47.15 |  |
| 11 | -81.16 | 0.44 | air |  |
| 12 | 75.53 | 17.48 | 1.7162 / 53.61 |  |
| 13 | 174.02 | 21.94 | air |  |
| 14 | 66.59 | 21.86 | 1.9276 / 21.34 |  |
| 15 | 64.7 | 16.82 | air |  |
| 16 | infinity | 0 | air | front face of the image amplifier, image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text.md, objective of FIG. 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the values for a focal length of 100. The real one is 25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom projection lens F/1.3 with a short afocal zoom attachment

- lens: US4094587A/table-c
- source: US4094587A
- example: Table C with the other lenses of table A, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for small-format film, by Vockenhuber and Hauser (Eumig). A fixed lens of four
elements, and in front of it a short attachment of three lenses, whose middle one moves and changes
the focal length by a factor of nearly two. From the patent "Afocal front attachment for zoom
objective". The lengths are for a focal length of about 1 and have to be scaled. The light is traced
from the screen to the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.5325 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d2 | d4 | d14 |
|---|---|---|---|---|
| 1 | 0.999 | 2.876 | 0.218 | 0.5351 |
| 2 | 1.892 | 0.196 | 2.898 | 0.5425 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.517 | 0.098 | 1.532 / 48.8 |  |
| 2 | -8.936 | d2 | air |  |
| 3 | 5.229 | 0.275 | 1.641 / 60.1 |  |
| 4 | -5.229 | d4 | air |  |
| 5 | 3.291 | 0.098 | 1.623 / 58.1 |  |
| 6 | 1.914 | 1.065 | air |  |
| 7 | 1.561 | 0.116 | 1.620 / 60.3 |  |
| 8 | -19.61 | 0.01 | air |  |
| 9 | 0.732 | 0.222 | 1.641 / 60.1 |  |
| 10 | 4.563 | 0.024 | air |  |
| 11 | -33.403 | 0.392 | 1.741 / 27.6 |  |
| 12 | 0.491 | 0.196 | air |  |
| 13 | 2.564 | 0.105 | 1.757 / 47.8 |  |
| 14 | -1.479 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.999 | mm | 0.021 | printed | text |
| f_2 | focal length | position 2 | 1.892 | mm | 0.032 | printed | text |
| f_lens_2 | focal length of the moving lens, surfaces 3 and 4 |  | 4.121 | mm | 0.005 | printed | text |
| f_rear | focal length of the four lenses behind the stop, surfaces 7 to 14 |  | 1.4 | mm | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts the diaphragm into the space between the attachment and the fixed lens, and
  does not say where in it. The size of the space, 1.065, is the example of the text.
- The focal lengths of the whole lens come out 1.9 and 1.5 percent longer than printed. The focal
  lengths of the single lenses, of the moving lens and of the four rear lenses follow from the table
  within 0.2 percent, so the table is right. The printed total is probably a thin-lens value.
- The table was read by an AI from the text of the patent and traced before it was taken.

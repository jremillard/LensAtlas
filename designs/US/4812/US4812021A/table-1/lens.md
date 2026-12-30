# Copying lens with movable groups, magnification 0.653 to 1.53, wide angle

- lens: US4812021A/table-1
- source: US4812021A
- example: Table I, FIG. 1
- type: reproduction lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 10
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A symmetric lens with ten elements by Xerox for a copying machine. The whole lens moves between the
paper and the drum to change the magnification. At the same time the two outer groups move out, and
the two inner groups move together so that the picture stays flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | Z1 | Z2 | image distance |
|---|---|---|---|---|
| 1 | 254.307 | 28.17 | 1.042 | 254.307 |
| 2 | 317.554 | 30.014 | 0.522 | 188.536 |
| 3 | 188.536 | 30.014 | 0.522 | 317.554 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.88 | 8.014 | 1.72825 / 28.3 | FD10 |
| 2 | 174.4465 | 2.5 | 1.64250 / 58.0 | LaCL6 |
| 3 | 39.6745 | Z1 | air |  |
| 4 | 66.4647 | 6.186 | 1.83400 / 37.3 | NbFD10 |
| 5 | 164.0424 | 2.278 | air |  |
| 6 | 358.5615 | 13.898 | 1.67270 / 32.2 | FD5 |
| 7 | 37.4018 | 16.905 | 1.65020 / 55.7 | LaCL2 |
| 8 | infinity | Z2 | air |  |
| 9 | infinity | Z2 | air | aperture stop |
| 10 | infinity | 16.905 | 1.65020 / 55.7 | LaCL2 |
| 11 | -37.4018 | 13.898 | 1.67270 / 32.2 | FD5 |
| 12 | -358.5615 | 2.278 | air |  |
| 13 | -164.0424 | 6.186 | 1.83400 / 37.3 | NbFD10 |
| 14 | -66.4647 | Z1 | air |  |
| 15 | -39.6745 | 2.5 | 1.64250 / 58.0 | LaCL6 |
| 16 | -174.4465 | 8.014 | 1.72825 / 28.3 | FD10 |
| 17 | -82.88 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | text |
| magnification_2 | magnification | position 2 | -0.653 |  | 0.00261 | printed | text |
| magnification_3 | magnification | position 3 | -1.531 |  | 0.00612 | printed | text, 1/0.653 |
| length_1 | distance from the object to the image | position 1 | 660.4 | mm | 7 | printed | text |
| length_2 | distance from the object to the image | position 2 | 660.4 | mm | 7 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without numbers. The indexes are those of the Hoya glasses for the d
  line. For the old glasses LaCL2 and LaCL6, 1.6502 / 55.7 and 1.6425 / 58.0 are taken.
- The distances to the object and to the image are not printed. They are calculated from the printed
  magnifications and spaces. The length from object to image is then 666.6 at the magnification 1
  and 666.7 at 0.653. That it stays the same proves the table. The printed length is 660.4. The
  small difference disappears if the index of LaCL2 is 0.0011 larger, so it comes from the old
  glasses.
- Field: the text gives a half field of 41 degrees at the magnification 1.
- The text has two values for the largest magnification, 1.523 and 1.55. The reverse of 0.653 is
  1.531 and is used here.
- Aperture: the text says that the lens is used at f/10 at the magnification 1. The focal lengths
  are not in the table: it gives 154.0 at the magnification 1 and 146.9 at the two others. The
  text names 145.792 to 145.559 for a small shift of the groups.
- The table was read by an AI from the text of the patent and traced before it was taken.

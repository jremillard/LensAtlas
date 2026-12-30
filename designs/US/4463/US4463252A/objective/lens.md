# Night vision goggle objective, 6 elements, 26.6 mm, f/1

- lens: US4463252A/objective
- source: US4463252A
- example: TABLE I, in text.md
- type: objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.6
- f_number: 1
- half_field_deg: 20
- wavelength_um: 0.706
- reading: AI

## Description

The front lens of a night vision goggle, by Baird. Three cemented pairs image the scene onto the
hollow front face of a fiber bundle, which leads the light to an image intensifier tube. The lens
works in red and near infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 706 nm. The table also has it at 546 and 852 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.129003 | 7.999999 | 1.528770 | L_1 |
| 2 | -32.156408 | 1.564999 | 1.686370 | L_2 |
| 3 | -1000.000393 | 0.782499 | air |  |
| 4 | 28.1682 | 13.30249 | 1.615480 | L_3 |
| 5 | -31.546746 | 6.259997 | 1.695380 | L_4 |
| 6 | infinity | 5.15 | air |  |
| 7 | 24.434965 | 8.356 | 1.615480 | L_5 |
| 8 | -15.239962 | 5.659998 | 1.695380 | L_6 |
| 9 | infinity | 2.47345 | air |  |
| 10 | -28.957816 | 0 | air | hollow front face of the fiber window, image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.6 | mm | 0.3 | printed | "about 26.6 mm" in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rear faces of the second and the third pair are in no table. The table numbers curved faces
  only, so they are taken as flat. With that the focal length is 26.77 mm (printed "about 26.6 mm")
  and the paraxial image lies 0.2 mm from the printed place, and the path difference on the axis is
  one wave at f/1. That proves the table.
- The signs of the radii 2, 5, 10 and 15 are missing in the tables. The claims have them: negative.
- The table was read by an AI from the text of the patent and traced before it was taken.

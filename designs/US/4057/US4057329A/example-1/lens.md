# Lens for microfilm size pictures, focal length adjustable by 2 percent, 38.9 mm, f/5.6

- lens: US4057329A/example-1
- source: US4057329A
- example: Table 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 38.53 to 39.35
- f_number: 5.6
- magnification: 0.0412 to 0.042
- wavelength_um: 0.5876
- reading: AI

## Description

A symmetrical lens of six elements by Bell & Howell for a picture 24 times smaller than the
original. The first and the last element can be moved a little by the same amount when the lens is
put together. This sets the focal length exactly, so that lenses can be used in matched pairs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- F-number 5.6 (the effective aperture in the text).
- Field: image heights up to 6.35.
- Image plane: calculated from the magnification, see the table.

| position | object distance | d2 | d9 | d11 |
|---|---|---|---|---|
| 1 | 975.26 | 1.0922 | 1.0922 | 22.3743 |
| 2 | 954.21 | 0.6477 | 0.6477 | 22.7932 |
| 3 | 937.15 | 0.2032 | 0.2032 | 23.1956 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.685 | 2.7178 | 1.734/51.7 |  |
| 2 | 48.5648 | d2 | air |  |
| 3 | 9.4488 | 2.9718 | 1.651/55.9 |  |
| 4 | 16.9418 | 0.889 | 1.722/29.3 |  |
| 5 | 7.239 | 4.9276 | air |  |
| 6 | infinity | 6.4516 | air | stop |
| 7 | -8.8646 | 0.889 | 1.62/36.4 |  |
| 8 | -31.115 | 2.6924 | 1.651/55.9 |  |
| 9 | -13.1572 | d9 | air |  |
| 10 | -148.082 | 3.0734 | 1.734/51.7 |  |
| 11 | -20.3454 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.35 | mm | 0.157 | printed | text.md: 1.5492, 1.53 and 1.5168 inches |
| f_2 | focal length | position 2 | 38.862 | mm | 0.155 | printed | text.md: 1.5492, 1.53 and 1.5168 inches |
| f_3 | focal length | position 3 | 38.527 | mm | 0.154 | printed | text.md: 1.5492, 1.53 and 1.5168 inches |
| image_1 | paraxial image behind the last surface | position 1 | 22.398 | mm | 0.12 | printed | Table 1, text.md: S7, .8818 inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is in inches. All lengths were multiplied by 25.4.
- The radius R3 is missing in the description. The claim has it: .3720.
- The patent counts a surface as positive if it bulges out of its own lens. Here the usual sign is
  used.
- Table 1 pairs the largest space S1 with the smallest S6. The text says that both outer elements
  move by the same amount toward or away from the middle. Then the printed focal lengths follow
  exactly (1.5168 and 1.5492 inches), and the image distance of position 1 too. So both spaces are
  the same here.
- The object distances were calculated from the printed ratios 24.299, 24 and 23.787.
- The table was read by an AI from the text of the patent and traced before it was taken.

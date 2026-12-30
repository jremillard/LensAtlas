# Afocal attachment, 5 elements, 4.0354e+07 mm

- lens: US4362366A/front-portion
- source: US4362366A
- example: TABLE II in text.md
- type: afocal attachment
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The front half of a focal length extender by Panavision for a 25 to 250 mm cinema zoom lens. It is
an afocal attachment that makes the focal length 1.41 times longer; as cylinder lenses it stretches
the picture in one direction.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. It is that of the zoom lens behind the attachment.
- Entrance pupil diameter: 84.6. This is the printed width of surface A, in mm.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 241.9096 | 15.748 | 1.62 | element 1 |
| 2 | -181.4322 | 10.16 | 1.621 | element 2 |
| 3 | infinity | 6.35 | air |  |
| 4 | -445.7954 | 15.24 | 1.621 | element 3 |
| 5 | -109.3978 | 27.2288 | air |  |
| 6 | -90.7034 | 12.7 | 1.62 | element 4 |
| 7 | -478.663 | 20.32 | air |  |
| 8 | -97.6884 | 15.24 | 1.62 | element 5 |
| 9 | -214.1474 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ang | angular magnification |  | 1.414 | 1 | 0.02 | printed | (8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints inches. They are changed here to mm.
- All radii of table II have the opposite sign here: the table counts a surface as positive if it is
  convex to the back. With the usual sign the attachment is not afocal; with the opposite one
  parallel light leaves parallel to 0.000001 and the beam is 1.40 times narrower.
- In the patent the elements are cylinder lenses that stretch the picture in one direction only. The
  text says that spherical lenses may be used if no anamorphic effect is wanted; the table is taken
  here as spherical.
- The rear portion (table I) is left out: its power of 1.414 cannot be compared, because its
  distance from the zoom lens is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

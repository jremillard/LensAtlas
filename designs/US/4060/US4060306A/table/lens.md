# Achromatic oil immersion condenser, NA 1.30

- lens: US4060306A/table
- source: US4060306A
- example: Table, in text.md
- type: microscope condenser
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A condenser for microscopes by American Optical. It focuses parallel light from below through oil
and the glass slide onto the specimen, over a spot of 2.4 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.526 in front of surface 1.
- Entrance pupil diameter 25.15.
- Field: image heights up to 1.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.54 | 8.73 | 1.6203 / 60.3 |  |
| 2 | -24.33 | 1.5 | 1.786 / 25.5 |  |
| 3 | -169.084 | 0.1 | air |  |
| 4 | 13.48 | 4.77 | 1.6203 / 60.3 |  |
| 5 | 32.96 | 0.1 | air |  |
| 6 | 7.77 | 6.13 | 1.651 / 55.8 |  |
| 7 | infinity | 4.12 | 1.786 / 25.5 |  |
| 8 | infinity | 0.4177 | 1.515 / 43.6 | immersion oil |
| 9 | infinity | 1.25 | 1.524 / 58.3 | glass slide |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last curved surface through oil and slide, distance in the slide |  | 1.25 | mm | 0.01 | printed | table, T6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the pupil diameter is 2 times the focal length of 9.674 mm times the numerical aperture
  1.30, calculated. The focal length is not printed.
- Stop: the front pupil plane outside the condenser, 1.526 mm in front of it (S1).
- The printed oil and slide put the focus exactly on the upper side of the slide: calculated 1.2503,
  printed 1.25 mm.
- The claim prints R2 as 24.33 without a minus sign. The table has the sign, and the lens is
  described as double convex.
- The table was read by an AI from the text of the patent and traced before it was taken.

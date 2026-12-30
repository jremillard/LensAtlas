# Zoom lens for a laser projector, 15 elements, angles times 0.57 to 1.52

- lens: US6057964A/preferred-embodiment
- source: US6057964A
- example: TABLES I and II in text.md
- type: projector lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projector lens by Carl Zeiss Jena GmbH from the patent "Process for imaging image points of a
video picture and associated apparatus". It has 15 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel towards the screen.

| position | d13 | d19 |
|---|---|---|
| 1 | 96.7 | 5.9 |
| 2 | 65.4 | 10.2 |
| 3 | 43 | 15.6 |
| 4 | 24.8 | 23.4 |
| 5 | 12.2 | 33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101 | 4 | 1.7343 / 28.2 | element 1 |
| 2 | 35 | 10 | 1.6225 / 63.2 | element 2 |
| 3 | -94 | 0.5 | air |  |
| 4 | 44 | 6 | 1.6225 / 63.2 | element 3 |
| 5 | 112 | 0.5 | air |  |
| 6 | 24 | 10 | 1.6225 / 63.2 | element 4 |
| 7 | 55 | 3 | 1.5343 / 48.5 | element 5 |
| 8 | 14 | 22 | air |  |
| 9 | infinity | 42 | air |  |
| 10 | 44 | 5 | 1.5421 / 59.4 | element 6 |
| 11 | -88 | 15 | air |  |
| 12 | 62 | 2 | 1.5848 / 40.6 | element 7 |
| 13 | 24 | d13 | air |  |
| 14 | 54 | 10 | 1.5187 / 64 | element 8 |
| 15 | -20 | 2 | 1.7923 / 47.2 | element 9 |
| 16 | -55 | 8 | air |  |
| 17 | 87 | 2 | 1.5848 / 40.6 | element 10 |
| 18 | 16 | 10 | 1.5544 / 63.2 | element 11 |
| 19 | -40 | d19 | air |  |
| 20 | -280 | 8 | 1.7617 / 27.4 | element 12 |
| 21 | -28 | 2 | 1.5187 / 64 | element 13 |
| 22 | 18 | 15 | air |  |
| 23 | -17 | 3 | 1.7923 / 47.2 | element 14 |
| 24 | -37 | 0.5 | air |  |
| 25 | 137 | 5 | 1.6539 / 55.6 | element 15 |
| 26 | -80 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_first | focal length of surfaces 1 to 8 |  | 48.89 | mm | 0.1 | printed | text.md, paragraph (35) |
| f_second_1 | focal length of surfaces 10 to 26 | position 1 | 84.9 | mm | 0.51 | printed | TABLE II in text.md |
| f_second_2 | focal length of surfaces 10 to 26 | position 2 | 63.5 | mm | 0.38 | printed | TABLE II in text.md |
| f_second_3 | focal length of surfaces 10 to 26 | position 3 | 48.2 | mm | 0.29 | printed | TABLE II in text.md |
| f_second_4 | focal length of surfaces 10 to 26 | position 4 | 35.8 | mm | 0.21 | printed | TABLE II in text.md |
| f_second_5 | focal length of surfaces 10 to 26 | position 5 | 27.2 | mm | 0.16 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for parallel light: the angles are multiplied by 0.572, 0.754, 0.970, 1.246 and 1.520 in
  the positions 1 to 5; the light leaves with a focus 230 mm to 5.5 m away.
- This lens stands behind the scanning mirrors of a laser television projector. It makes the angle
  of the laser beam smaller or larger, and so the picture on the screen, without changing the
  distance to the screen. The light enters and leaves nearly parallel.
- The first half (surfaces 1 to 8) makes a picture near surface 9, the second half (surfaces 10 to
  26) zooms. The magnification of the angles is the ratio of the two focal lengths, 48.89 / 84.9 to
  48.89 / 27.2.
- The patent numbers the surfaces 91 to 116; here they are 1 to 26.
- The indices and Abbe numbers are those of Schott glasses at the e line (546.1 nm), such as SF10,
  PSK53 and LF5. The patent does not name the line.
- Two radii are misprints. Surface 5 (95) is printed as 162; used here: 112. The first half then has
  a focal length of 48.86 (printed 48.89), with 162 it is 44.6. Surface 20 (110) is printed as -200;
  used here: -280. The five focal lengths of the second half are then 84.7, 63.2, 48.1, 35.8 and
  27.3, as printed within 0.5 percent, and its front focus stays in place, which is the purpose of
  the patent; with -200 they are up to 4 percent too short.
- The table was read by an AI from the text of the patent and traced before it was taken.

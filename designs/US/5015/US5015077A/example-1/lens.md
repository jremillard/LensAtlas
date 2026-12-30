# Zoom projection lens for microfilm, 19.5 to 41.6 mm, 23 to 50 times

- lens: US5015077A/example-1
- source: US5015077A
- example: Example 1, tables 2 and 5, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for reading microfilm on a screen, enlarged 23 to 50 times, by Minolta. A negative front
group stands still, and two positive groups and a weak one move behind it. There is room for a prism
that turns the picture. The last plate is the glass of the film holder. The light is traced from the
screen to the film. From the patent "Zoom lens system for use in a microfilm projection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 972.8 from surface 1.
- Stop: surface 6.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | magnification | focal length | F-number | half field (deg) | d6 | d9 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04348 | 41.6 | 5.2 | 12.24 | 1.97 | 0.41 | 12.58 | 6.94 |
| 2 | -0.02634 | 25.5 | 3.4 | 12.24 | 8.57 | 4.33 | 5.63 | 3.37 |
| 3 | -0.02001 | 19.5 | 2.9 | 12.26 | 13.16 | 3.67 | 0.56 | 4.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.24 | 1.8074 / 31.6 |  |
| 2 | -13.55 | 0.98 | 1.4875 / 70.4 |  |
| 3 | 24.12 | 2.18 | air |  |
| 4 | -11.88 | 0.98 | 1.8500 / 40.0 |  |
| 5 | -24.07 | 0.49 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 95.13 | 5.74 | 1.6180 / 63.4 |  |
| 8 | -11.95 | 1.18 | 1.8467 / 23.8 |  |
| 9 | -31.26 | d9 | air |  |
| 10 | 22.5 | 4.89 | 1.7569 / 29.7 |  |
| 11 | -126.06 | 0.15 | air |  |
| 12 | 20 | 10.06 | 1.4875 / 70.4 |  |
| 13 | -14.82 | 1.28 | 1.8467 / 23.8 |  |
| 14 | -23.48 | 0.15 | air |  |
| 15 | -59.87 | 1.31 | 1.8467 / 23.8 |  |
| 16 | 10.83 | 0.93 | air |  |
| 17 | 18.43 | 4.01 | 1.8467 / 23.8 |  |
| 18 | -25.07 | 1.02 | air |  |
| 19 | -11.5 | 0.98 | 1.8500 / 40.0 |  |
| 20 | 158.91 | d20 | air |  |
| 21 | 193.32 | 3.49 | 1.8467 / 23.8 |  |
| 22 | -26.7 | 0.15 | air |  |
| 23 | -84.2 | 0.98 | 1.8500 / 40.0 |  |
| 24 | infinity | d24 | air |  |
| 25 | infinity | 3 | 1.5168 / 64.2 | film holder |
| 26 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.6 | mm | 0.17 | printed | table 2 |
| f_2 | focal length | position 2 | 25.5 | mm | 0.1 | printed | table 2 |
| f_3 | focal length | position 3 | 19.5 | mm | 0.08 | printed | table 2 |
| magnification_1 | magnification | position 1 | -0.04348 |  | 0.0009 | printed | table 5 |
| magnification_3 | magnification | position 3 | -0.02 |  | 0.0004 | printed | table 5 |
| length | sum of all thicknesses, surface 1 to the last one |  | 68.087 | mm | 0.06 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints: the table prints r5 as 24.07 and the index of the third lens as 1.7545. With -24.07 and
  1.8500 all three focal lengths follow, the film lies on the back of the film holder at all three
  positions, and the screen stays where it is. The other two examples have a negative r5 and 1.8500
  / 40.0, with the same Abbe number.
- The distance of the screen is not printed. It is calculated from the first position and the
  printed magnification of 1/23. With it the film lies on the back of the film holder at every
  position within 0.1 mm.
- Aperture: table 5 prints F/5.2, 3.4 and 2.9 for the three focal lengths. The lens table prints
  only 5.2.
- The table was read by an AI from the text of the patent and traced before it was taken.

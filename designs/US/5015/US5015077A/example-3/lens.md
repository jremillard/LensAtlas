# Zoom projection lens for microfilm, 20.7 to 42.2 mm, 23 to 48 times

- lens: US5015077A/example-3
- source: US5015077A
- example: Example 3, tables 4 and 5, in text.md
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

- Object at a distance of 993.3 from surface 1.
- Stop: surface 6.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | magnification | focal length | F-number | half field (deg) | d6 | d9 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04348 | 42.2 | 5.2 | 12 | 1 | 0.4 | 11.36 | 8.71 |
| 2 | -0.02632 | 26 | 3.4 | 12 | 8.8 | 3.25 | 5.94 | 3.51 |
| 3 | -0.02084 | 20.7 | 2.9 | 12.1 | 12.77 | 2.92 | 0.59 | 5.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.86 | 1.8467 / 23.8 |  |
| 2 | -14.08 | 1 | 1.6057 / 37.8 |  |
| 3 | 32.6 | 2.17 | air |  |
| 4 | -13.92 | 1 | 1.8500 / 40.0 |  |
| 5 | -24.92 | 0.5 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 63.53 | 5.96 | 1.6180 / 63.4 |  |
| 8 | -11.84 | 1.2 | 1.8467 / 23.8 |  |
| 9 | -52.48 | d9 | air |  |
| 10 | 26.74 | 4.67 | 1.8074 / 31.6 |  |
| 11 | -51.73 | 0.15 | air |  |
| 12 | 14.52 | 8.65 | 1.4875 / 70.4 |  |
| 13 | -17.49 | 1.3 | 1.8467 / 23.8 |  |
| 14 | -32.47 | 0.15 | air |  |
| 15 | -94.29 | 1.5 | 1.8500 / 40.0 |  |
| 16 | 8.8 | 1.05 | air |  |
| 17 | 18.03 | 2.88 | 1.8467 / 23.8 |  |
| 18 | -26.14 | 0.79 | air |  |
| 19 | -12.8 | 1 | 1.8074 / 31.6 |  |
| 20 | 65.05 | d20 | air |  |
| 21 | 79.72 | 4.42 | 1.7440 / 44.9 |  |
| 22 | -19.8 | 0.15 | air |  |
| 23 | -39.5 | 1.5 | 1.8500 / 40.0 |  |
| 24 | infinity | d24 | air |  |
| 25 | infinity | 3 | 1.5168 / 64.2 | film holder |
| 26 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.2 | mm | 0.17 | printed | table 4 |
| f_2 | focal length | position 2 | 26 | mm | 0.1 | printed | table 4 |
| f_3 | focal length | position 3 | 20.7 | mm | 0.08 | printed | table 4 |
| magnification_1 | magnification | position 1 | -0.04348 |  | 0.0009 | printed | table 5 |
| magnification_3 | magnification | position 3 | -0.02083 |  | 0.0004 | printed | table 5 |
| length | sum of all thicknesses, surface 1 to the last one |  | 66.374 | mm | 0.06 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints r2 as -14.8. With -14.08 all three focal lengths follow, the film lies
  on the back of the film holder at all three positions, and the screen stays where it is.
- The distance of the screen is not printed. It is calculated from the first position and the
  printed magnification of 1/23. With it the film lies on the back of the film holder at every
  position within 0.1 mm.
- Aperture: table 5 prints F/5.2, 3.4 and 2.9 for the three focal lengths. The lens table prints
  only 5.2.
- The table was read by an AI from the text of the patent and traced before it was taken.

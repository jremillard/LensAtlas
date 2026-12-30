# Zoom projection lens for microfilm, 19.8 to 42.3 mm, 23 to 50 times

- lens: US5015077A/example-2
- source: US5015077A
- example: Example 2, tables 3 and 5, in text.md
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

- Object at a distance of 990.8 from surface 1.
- Stop: surface 6.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | magnification | focal length | F-number | half field (deg) | d6 | d9 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04348 | 42.3 | 5.2 | 12 | 2 | 0.4 | 12.56 | 7.4 |
| 2 | -0.02632 | 26 | 3.4 | 12 | 8.74 | 4.47 | 5.69 | 3.51 |
| 3 | -0.02001 | 19.8 | 2.9 | 12.1 | 13.38 | 3.82 | 0.57 | 4.63 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.86 | 1.8074 / 31.6 |  |
| 2 | -13.77 | 1 | 1.4875 / 70.4 |  |
| 3 | 24.55 | 2.24 | air |  |
| 4 | -12.06 | 1 | 1.8500 / 40.0 |  |
| 5 | -24.49 | 0.5 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 95.45 | 5.83 | 1.6180 / 63.4 |  |
| 8 | -12.17 | 1.2 | 1.8467 / 23.8 |  |
| 9 | -31.85 | d9 | air |  |
| 10 | 22.79 | 5.07 | 1.7569 / 29.7 |  |
| 11 | -128.25 | 0.15 | air |  |
| 12 | 20.34 | 10.15 | 1.4875 / 70.4 |  |
| 13 | -15.04 | 1.3 | 1.8467 / 23.8 |  |
| 14 | -23.9 | 0.15 | air |  |
| 15 | -60.81 | 1.2 | 1.8467 / 23.8 |  |
| 16 | 11 | 0.81 | air |  |
| 17 | 18.72 | 4.41 | 1.8467 / 23.8 |  |
| 18 | -25.5 | 1.03 | air |  |
| 19 | -11.69 | 1 | 1.8500 / 40.0 |  |
| 20 | 154.75 | d20 | air |  |
| 21 | 192.47 | 3.56 | 1.8467 / 23.8 |  |
| 22 | -27 | 0.15 | air |  |
| 23 | -85.07 | 1 | 1.8500 / 40.0 |  |
| 24 | infinity | d24 | air |  |
| 25 | infinity | 3 | 1.5168 / 64.2 | film holder |
| 26 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.3 | mm | 0.17 | printed | table 3 |
| f_2 | focal length | position 2 | 26 | mm | 0.1 | printed | table 3 |
| f_3 | focal length | position 3 | 19.8 | mm | 0.08 | printed | table 3 |
| magnification_1 | magnification | position 1 | -0.04348 |  | 0.0009 | printed | table 5 |
| magnification_3 | magnification | position 3 | -0.02 |  | 0.0004 | printed | table 5 |
| length | sum of all thicknesses, surface 1 to the last one |  | 68.965 | mm | 0.06 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 5 prints the half angle of the middle position of example 2 as 120. It must be 12.0.
- The distance of the screen is not printed. It is calculated from the first position and the
  printed magnification of 1/23. With it the film lies on the back of the film holder at every
  position within 0.1 mm.
- Aperture: table 5 prints F/5.2, 3.4 and 2.9 for the three focal lengths. The lens table prints
  only 5.2.
- The table was read by an AI from the text of the patent and traced before it was taken.

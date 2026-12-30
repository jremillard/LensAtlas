# Zoom lens for a microfilm reader, 20 to 28 times

- lens: US4824236A/table-1
- source: US4824236A
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Throws an enlarged picture of a microfilm on a screen. The stop stands still in front of the lens,
on the side of the screen, so there is room for a prism that turns the picture. By Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d1 | d9 | d15 | d18 | F-number |
|---|---|---|---|---|---|---|
| 1 | 1298.4 | 0 | 0.418 | 19.931 | 9.612 | 4.8 |
| 2 | 1298.4 | 11.419 | 4.632 | 8.206 | 5.704 |  |
| 3 | 1298.4 | 17.247 | 8.707 | 0.779 | 3.228 |  |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 20.068 | 4.143 | 1.76200 / 40.36 |  |
| 3 | 1858.77 | 1.516 | air |  |
| 4 | -45.65 | 4.081 | 1.75520 / 27.51 |  |
| 5 | 21.324 | 1.766 | air |  |
| 6 | 69.528 | 5.488 | 1.71700 / 47.86 |  |
| 7 | -42.026 | 0.895 | air |  |
| 8 | -294.949 | 2.42 | 1.74400 / 44.93 |  |
| 9 | -56.186 | d9 | air |  |
| 10 | 65.236 | 2.496 | 1.75690 / 29.69 |  |
| 11 | -30.267 | 1.105 | air |  |
| 12 | -55.343 | 2.212 | 1.65446 / 33.86 |  |
| 13 | 65.071 | 1.614 | air |  |
| 14 | -18.248 | 0.946 | 1.74000 / 31.72 |  |
| 15 | 66.099 | d15 | air |  |
| 16 | 86.008 | 5 | 1.74400 / 44.93 |  |
| 17 | -30.416 | 1.677 | 1.60342 / 38.01 |  |
| 18 | -120.876 | d18 | air |  |
| 19 | infinity | 3 | 1.51680 / 64.12 |  |
| 20 | infinity | 7.055788 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63 | mm | 0.15 | printed | header of the table |
| f_2 | focal length | position 2 | 52.5 | mm | 0.15 | printed | header of the table |
| f_3 | focal length | position 3 | 45 | mm | 0.15 | printed | header of the table |
| m_1 | magnification | position 1 | -0.05 |  | 0.0006 | printed | header of the table |
| m_2 | magnification | position 2 | -0.042 |  | 0.0005 | printed | header of the table |
| m_3 | magnification | position 3 | -0.036 |  | 0.00043 | printed | header of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the film, against the light. The film lies behind the glass
  plate, surfaces 19 and 20.
- The distance of the screen is not printed. 1298 mm is calculated from the magnification 0.050.
  With this one distance the film lies 7.06, 7.06 and 7.06 behind the plate at the three positions,
  so it stays in focus.
- The F-number 4.8 on the side of the film is printed for 63 mm. On the side of the screen it is 96
  at all positions.
- The patent prints the same sum of all spaces, 68.302, for the three positions, and the table
  agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

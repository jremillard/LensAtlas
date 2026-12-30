# Zoom lens for a microfilm reader, 20 to 28 times

- lens: US4824236A/table-2
- source: US4824236A
- example: Table 2, in text.md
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
| 1 | 1292.7 | 0.5 | 1.8 | 21.5 | 8.425 | 4.8 |
| 2 | 1292.7 | 11.411 | 6.58 | 9.731 | 4.502 |  |
| 3 | 1292.7 | 16.648 | 11.189 | 2.347 | 2.04 |  |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 18.893 | 4.1 | 1.76200 / 40.36 |  |
| 3 | 99.555 | 1.5 | air |  |
| 4 | -55.909 | 4.8 | 1.75520 / 27.51 |  |
| 5 | 20.006 | 1.8 | air |  |
| 6 | 51.415 | 2.6 | 1.74350 / 49.24 |  |
| 7 | -45.455 | 0.9 | air |  |
| 8 | -213.315 | 2.6 | 1.78100 / 44.55 |  |
| 9 | -56.193 | d9 | air |  |
| 10 | 46.974 | 3.2 | 1.75690 / 29.69 |  |
| 11 | -28.957 | 1.2 | air |  |
| 12 | -29.053 | 1 | 1.65446 / 33.86 |  |
| 13 | 60 | 2 | air |  |
| 14 | -23.796 | 1.1 | 1.74000 / 31.72 |  |
| 15 | 54.165 | d15 | air |  |
| 16 | 55.316 | 6.5 | 1.74400 / 44.93 |  |
| 17 | -33.011 | 1.7 | 1.60342 / 38.01 |  |
| 18 | -323.724 | d18 | air |  |
| 19 | infinity | 3 | 1.51680 / 64.12 |  |
| 20 | infinity | 3.941091 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63 | mm | 0.15 | printed | header of the table |
| f_2 | focal length | position 2 | 52.4 | mm | 0.15 | printed | header of the table |
| f_3 | focal length | position 3 | 44.9 | mm | 0.15 | printed | header of the table |
| m_1 | magnification | position 1 | -0.05 |  | 0.0006 | printed | header of the table |
| m_2 | magnification | position 2 | -0.042 |  | 0.0005 | printed | header of the table |
| m_3 | magnification | position 3 | -0.036 |  | 0.00043 | printed | header of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the screen to the film, against the light. The film lies behind the glass
  plate, surfaces 19 and 20.
- The distance of the screen is not printed. 1293 mm is calculated from the magnification 0.050.
  With this one distance the film lies 3.94, 3.94 and 3.94 behind the plate at the three positions,
  so it stays in focus.
- The F-number 4.8 on the side of the film is printed for 63 mm. On the side of the screen it is 96
  at all positions.
- The patent prints the same sum of all spaces, 70.225, for the three positions, and the table
  agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

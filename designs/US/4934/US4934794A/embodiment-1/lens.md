# Projection zoom lens for microfilm, 62 to 88 mm, 8 lenses

- lens: US4934794A/embodiment-1
- source: US4934794A
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 61.9 to 88.3
- magnification: -0.0741 to -0.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that throws microfilm onto the screen of a reader, 13.5 to 20 times enlarged, by
Minolta. The first lens group stands still and the other two move, so the lens stays short. The
table runs from the screen to the film. From the patent "Zoom lens system for use in microfilm
projection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: 12 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d4 | d13 | d17 | effective F-number |
|---|---|---|---|---|---|---|
| 1 | -0.07407 | 1266.88 | 2 | 2.5 | 65.34 | 7.1 |
| 2 | -0.05988 | 1267.89 | 13.612 | 7.274 | 48.95 | 6.3 |
| 3 | -0.05 | 1268.51 | 22.343 | 14.528 | 32.969 | 5.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.775 | 1.63 | 1.78590 / 43.93 |  |
| 2 | 28.711 | 5.71 | air |  |
| 3 | 29.958 | 2.59 | 1.80518 / 25.43 |  |
| 4 | 44.098 | d4 | air |  |
| 5 | 42.526 | 3 | 1.62041 / 60.29 |  |
| 6 | 408.909 | 0.2 | air |  |
| 7 | 26.341 | 4 | 1.62041 / 60.29 |  |
| 8 | 181.496 | 2.84 | air |  |
| 9 | -104.409 | 6.42 | 1.71736 / 29.42 |  |
| 10 | 21.83 | 5.92 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 79.259 | 4.4 | 1.71300 / 53.93 |  |
| 13 | -43.437 | d13 | air |  |
| 14 | -80.793 | 3.14 | 1.75520 / 27.51 |  |
| 15 | -37.315 | 4.22 | air |  |
| 16 | -32.134 | 2.12 | 1.72342 / 37.88 |  |
| 17 | -290.703 | d17 | air |  |
| 18 | infinity | 3 | 1.51680 / 64.20 | film holder |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.3 | mm | 0.35 | printed | table 1 |
| f_2 | focal length | position 2 | 73.1 | mm | 0.29 | printed | table 1 |
| f_3 | focal length | position 3 | 61.9 | mm | 0.25 | printed | table 1 |
| f_group1 | focal length of the first group |  | -127.6 | mm | 0.6 | printed | table 2 |
| f_group2 | focal length of the second group |  | 47.6 | mm | 0.2 | printed | table 2 |
| f_group3 | focal length of the third group |  | -122.7 | mm | 0.5 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 12 is printed as -41.437. With -43.437 the three focal lengths and that of the second group
  agree with the printed ones within 0.2 %, and the distance from screen to film stays nearly
  constant. As printed they are 5.5 to 6.4 % off. A single other changed digit (radius 5, 44.526)
  also gives the focal lengths, but not the constant distance.
- The effective F-numbers are on the side of the film. They are not used as an input.
- The stop: the text gives 12 mm as the diameter of the light through the second group.
- The object distances are not printed. They are calculated from the printed magnifications (13.5,
  16.7 and 20 times). The film then lies at the back of the glass plate, within 0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

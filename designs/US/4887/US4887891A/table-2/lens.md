# Zoom lens for a microfilm reader, 25.7 to 33.5 mm, F/2.8 to F/3.7

- lens: US4887891A/table-2
- source: US4887891A
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projects microfilm on the screen of a reader, enlarged 38 to 50 times. The stop is inside the front
group and moves with it. The table runs from the screen to the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d10 | d16 | F-number |
|---|---|---|---|---|
| 1 | 1321.9 | 2.64 | 16.8868 | 3.7 |
| 2 | 1295 | 5.471 | 10.3301 | 3.2 |
| 3 | 1312.4 | 8.314 | 5.2814 | 2.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.26 | 3.5 | 1.80700 / 39.71 |  |
| 2 | -158.905 | 0.1 | air |  |
| 3 | infinity | 1.9 | air | aperture stop |
| 4 | -14.947 | 1.835 | 1.68300 / 32.07 |  |
| 5 | 28.437 | 2.5 | air |  |
| 6 | -83.468 | 2.5 | 1.70800 / 53.23 |  |
| 7 | -15.99 | 0.1 | air |  |
| 8 | 41.979 | 0.7 | 1.67339 / 29.25 |  |
| 9 | 13.808 | 2.446 | 1.65890 / 56.41 |  |
| 10 | -30.793 | d10 | air |  |
| 11 | -24.481 | 1.8 | 1.80518 / 25.43 |  |
| 12 | -16.348 | 3.032 | air |  |
| 13 | -14.624 | 1.118 | 1.71700 / 47.86 |  |
| 14 | 15.297 | 0.465 | air |  |
| 15 | 15.52 | 2.11 | 1.67100 / 51.73 |  |
| 16 | 571.271 | d16 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.5 | mm | 0.14 | printed | Table 2 |
| f_2 | focal length | position 2 | 29.1 | mm | 0.14 | printed | Table 2 |
| f_3 | focal length | position 3 | 25.7 | mm | 0.14 | printed | Table 2 |
| m_1 | magnification | position 1 | -0.026 |  | 0.0003 | printed | Table 2 |
| m_2 | magnification | position 2 | -0.023 |  | 0.0003 | printed | Table 2 |
| m_3 | magnification | position 3 | -0.02 |  | 0.0003 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the distance to the glass plate that holds the film (14.9, 8.325, 3.283) and the
  thickness of that plate, 3 mm, but not its index. So the plate is left out here and the last
  thickness is the paraxial focus. It lies about 2 mm behind the printed distance, which is what 3
  mm of ordinary glass amounts to.
- The screen distance is not printed. It is the one that gives the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

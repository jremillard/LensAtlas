# Zoom lens for a microfilm reader, 25.9 to 33.8 mm, F/2.8 to F/3.7

- lens: US4887891A/table-1
- source: US4887891A
- example: Table 1, in text.md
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
| 1 | 1335.8 | 3.2 | 15.4413 | 3.7 |
| 2 | 1307.6 | 5.857 | 9.3283 | 3.2 |
| 3 | 1324.9 | 8.516 | 4.6401 | 2.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.51 | 3.5 | 1.83400 / 37.05 |  |
| 2 | -92.188 | 0 | air |  |
| 3 | infinity | 2 | air | aperture stop |
| 4 | -14.978 | 1.8 | 1.72100 / 33.40 |  |
| 5 | 31.2 | 2.5 | air |  |
| 6 | -104.566 | 2.5 | 1.71300 / 53.93 |  |
| 7 | -16.265 | 0.1 | air |  |
| 8 | 49.696 | 1 | 1.67339 / 29.25 |  |
| 9 | 13.787 | 4.3 | 1.65830 / 58.52 |  |
| 10 | -27.797 | d10 | air |  |
| 11 | -24.367 | 2 | 1.80518 / 25.43 |  |
| 12 | -16.128 | 3 | air |  |
| 13 | -14.036 | 1.1 | 1.71700 / 47.86 |  |
| 14 | 15.154 | 0.335 | air |  |
| 15 | 15.256 | 2.6 | 1.67100 / 51.73 |  |
| 16 | 318.607 | d16 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.8 | mm | 0.14 | printed | Table 1 |
| f_2 | focal length | position 2 | 29.3 | mm | 0.14 | printed | Table 1 |
| f_3 | focal length | position 3 | 25.9 | mm | 0.14 | printed | Table 1 |
| m_1 | magnification | position 1 | -0.026 |  | 0.0003 | printed | Table 1 |
| m_2 | magnification | position 2 | -0.023 |  | 0.0003 | printed | Table 1 |
| m_3 | magnification | position 3 | -0.02 |  | 0.0003 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 0.0335 for the space between surfaces 14 and 15. It must be 0.335: only then do
  the printed focal lengths, the printed total lengths (42.914 and 40.893), the ratio of the focal
  lengths of the groups (-0.8257) and a still image come out.
- The patent prints the distance to the glass plate that holds the film (13.454, 7.322, 2.642) and
  the thickness of that plate, 3 mm, but not its index. So the plate is left out here and the last
  thickness is the paraxial focus. It lies about 2 mm behind the printed distance, which is what 3
  mm of ordinary glass amounts to.
- The screen distance is not printed. It is the one that gives the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

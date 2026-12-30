# Endoscope objective with two focal lengths and four groups, 1.328 to 1.987 mm

- lens: US6844985B2/embodiment-2
- source: US6844985B2
- example: Embodiment 2, in text.md (Table 2)
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The groups move so that a near object is seen larger. By Pentax.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.7 behind surface 2, as printed in the patent.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d4 | d7 | d12 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.636 | 1.378 | 0.3 | 0.05 | 5.73 | 70.5 |
| 2 | 2.5 | 0.79 | 0.766 | 2.758 | 0.05 | 6.43 | 30.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.594 | d2 | air |  |
| 3 | -11.548 | 1.719 | 1.88300 / 40.8 |  |
| 4 | -2.016 | d4 | air |  |
| 5 | 8.166 | 0.3 | 1.84666 / 23.8 |  |
| 6 | 1.667 | 1.289 | 1.64000 / 60.1 |  |
| 7 | -3.199 | d7 | air |  |
| 8 | -5.031 | 0.3 | 1.88300 / 40.8 |  |
| 9 | -18.554 | 0.928 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.328 | mm | 0.012 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.987 | mm | 0.012 | printed | Table 2 |
| m_1 | magnification | position 1 | -0.121 |  | 0.002 | printed | Table 2 |
| m_2 | magnification | position 2 | -0.825 |  | 0.002 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is that far "from the front side" of the second group. It is
  taken in front: then the image height at the printed half fields is the same in both positions
  (1.37 and 1.36), inside the lens it is not.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective with two focal lengths and four groups, 1.32 to 2 mm

- lens: US6844985B2/embodiment-1
- source: US6844985B2
- example: Embodiment 1, in text.md (Table 1)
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
| 1 | 10 | 3.007 | 0.651 | 0.321 | 0.05 | 5.74 | 70.6 |
| 2 | 2.5 | 0.978 | 1.078 | 1.922 | 0.05 | 6.72 | 29.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.999 | d2 | air |  |
| 3 | -221.978 | 1.736 | 1.87433 / 43.3 |  |
| 4 | -2.069 | d4 | air |  |
| 5 | 9.374 | 0.312 | 1.84666 / 23.8 |  |
| 6 | 1.631 | 1.1 | 1.66792 / 62.7 |  |
| 7 | -3.552 | d7 | air |  |
| 8 | -2.749 | 0.3 | 1.85026 / 32.3 |  |
| 9 | -5.986 | 0.923 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.32 | mm | 0.012 | printed | Table 1 |
| f_2 | focal length | position 2 | 2 | mm | 0.012 | printed | Table 1 |
| m_1 | magnification | position 1 | -0.119 |  | 0.002 | printed | Table 1 |
| m_2 | magnification | position 2 | -0.827 |  | 0.002 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is that far "from the front side" of the second group. It is
  taken in front: then the image height at the printed half fields is the same in both positions
  (1.37 and 1.36), inside the lens it is not.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective with two focal lengths and four groups, 1.303 to 1.941 mm

- lens: US6844985B2/embodiment-3
- source: US6844985B2
- example: Embodiment 3, in text.md (Table 3)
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
| 1 | 10 | 2.368 | 0.931 | 0.32 | 0.05 | 5.78 | 69.8 |
| 2 | 2.5 | 0.73 | 0.305 | 2.584 | 0.05 | 7.05 | 30.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.675 | d2 | air |  |
| 3 | infinity | 1.29 | 1.77250 / 49.6 |  |
| 4 | -1.71 | d4 | air |  |
| 5 | 8.45 | 0.3 | 1.84666 / 23.8 |  |
| 6 | 1.517 | 1.1 | 1.58913 / 61.2 |  |
| 7 | -2.332 | d7 | air |  |
| 8 | -2.459 | 0.31 | 1.84666 / 23.8 |  |
| 9 | -3.673 | 0.705 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.303 | mm | 0.012 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.941 | mm | 0.012 | printed | Table 3 |
| m_1 | magnification | position 1 | -0.119 |  | 0.002 | printed | Table 3 |
| m_2 | magnification | position 2 | -0.826 |  | 0.002 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is that far "from the front side" of the second group. It is
  taken in front: then the image height at the printed half fields is the same in both positions
  (1.37 and 1.36), inside the lens it is not.
- The table was read by an AI from the text of the patent and traced before it was taken.

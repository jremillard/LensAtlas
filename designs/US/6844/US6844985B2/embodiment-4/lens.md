# Endoscope objective with two focal lengths and four groups, 1.426 to 1.988 mm

- lens: US6844985B2/embodiment-4
- source: US6844985B2
- example: Embodiment 4, in text.md (Table 4)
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
| 1 | 10 | 2.562 | 0.3 | 0.3 | 0.05 | 5.77 | 62.2 |
| 2 | 2.5 | 0.981 | 0.4 | 1.771 | 0.05 | 6.93 | 30.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 2.1 | d2 | air |  |
| 3 | -71.482 | 1.497 | 1.80400 / 46.6 |  |
| 4 | -1.661 | d4 | air |  |
| 5 | infinity | 1.2 | 1.69680 / 55.5 |  |
| 6 | -1.227 | 0.3 | 1.84666 / 23.8 |  |
| 7 | -3.56 | d7 | air |  |
| 8 | -2.527 | 0.45 | 1.84666 / 23.8 |  |
| 9 | -4.431 | 1.026 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.426 | mm | 0.012 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.988 | mm | 0.012 | printed | Table 4 |
| m_1 | magnification | position 1 | -0.13 |  | 0.002 | printed | Table 4 |
| m_2 | magnification | position 2 | -0.827 |  | 0.002 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is that far "from the front side" of the second group. It is
  taken in front: then the image height at the printed half fields is the same in both positions
  (1.37 and 1.36), inside the lens it is not.
- The table was read by an AI from the text of the patent and traced before it was taken.

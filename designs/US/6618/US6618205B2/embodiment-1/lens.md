# Endoscope objective with two focal lengths for a close look, 1.28 to 1.89 mm

- lens: US6618205B2/embodiment-1
- source: US6618205B2
- example: Embodiment 1, in text.md (Table 1)
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The second group and the image sensor side move so that a near object is seen larger. By Pentax.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d8 | d11 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.92 | 1.26 | 0.05 | 5.8 | 70.1 |
| 2 | 2.5 | 1.18 | 3.42 | 0.05 | 7.5 | 36.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.138 | d2 | air |  |
| 3 | infinity | 0.06 | air | aperture stop |
| 4 | 5.481 | 0.8 | 1.83481 / 42.7 |  |
| 5 | -2.31 | 1.13 | air |  |
| 6 | 9.115 | 0.3 | 1.84666 / 23.8 |  |
| 7 | 1.338 | 1.31 | 1.58913 / 61.2 |  |
| 8 | -2.479 | d8 | air |  |
| 9 | infinity | 1 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 11 | infinity | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.28 | mm | 0.012 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.89 | mm | 0.012 | printed | Table 1 |
| m_1 | magnification | position 1 | -0.12 |  | 0.006 | printed | Table 1 |
| m_2 | magnification | position 2 | -0.66 |  | 0.006 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is not printed. At the printed half fields the middle ray reaches 1.37 and 1.37
  in the two positions, as it should for one sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.

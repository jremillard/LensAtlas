# Endoscope objective with two focal lengths for a close look, 1.3 to 1.89 mm

- lens: US6618205B2/embodiment-4
- source: US6618205B2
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

The second group and the image sensor side move so that a near object is seen larger. By Pentax.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d10 | d13 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.02 | 1.16 | 0.05 | 5.7 | 70.3 |
| 2 | 2.5 | 0.4 | 3.23 | 0.05 | 7.3 | 36.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.138 | 0.38 | air |  |
| 3 | 2.586 | 0.54 | 1.84666 / 23.8 |  |
| 4 | 2.632 | d4 | air |  |
| 5 | infinity | 0.06 | air | aperture stop |
| 6 | 7.835 | 1.13 | 1.88300 / 40.8 |  |
| 7 | -1.92 | 1.03 | air |  |
| 8 | 15.798 | 0.3 | 1.84666 / 23.8 |  |
| 9 | 1.466 | 1.24 | 1.58913 / 61.2 |  |
| 10 | -2.543 | d10 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.3 | mm | 0.012 | printed | Table 4 |
| f_2 | focal length | position 2 | 1.89 | mm | 0.012 | printed | Table 4 |
| m_1 | magnification | position 1 | -0.12 |  | 0.006 | printed | Table 4 |
| m_2 | magnification | position 2 | -0.66 |  | 0.006 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is not printed. At the printed half fields the middle ray reaches 1.37 and 1.36
  in the two positions, as it should for one sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective with two focal lengths for a close look, 1.64 to 1.88 mm

- lens: US6618205B2/embodiment-6
- source: US6618205B2
- example: Embodiment 6, in text.md (Table 6)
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
| 1 | 10 | 1.15 | 1.77 | 0.05 | 5.8 | 50.2 |
| 2 | 2.5 | 0.86 | 3.04 | 0.05 | 6.7 | 37.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.573 | d2 | air |  |
| 3 | infinity | 0.08 | air | aperture stop |
| 4 | -19.479 | 1.58 | 1.80400 / 46.6 |  |
| 5 | -1.732 | 0.91 | air |  |
| 6 | 7.086 | 0.3 | 1.84666 / 23.8 |  |
| 7 | 1.543 | 1.2 | 1.64000 / 60.1 |  |
| 8 | -4.449 | d8 | air |  |
| 9 | infinity | 1 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 11 | infinity | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.64 | mm | 0.012 | printed | Table 6 |
| f_2 | focal length | position 2 | 1.88 | mm | 0.012 | printed | Table 6 |
| m_1 | magnification | position 1 | -0.16 |  | 0.006 | printed | Table 6 |
| m_2 | magnification | position 2 | -0.66 |  | 0.006 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is not printed. At the printed half fields the middle ray reaches 1.37 and 1.36
  in the two positions, as it should for one sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.

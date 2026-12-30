# Endoscope objective with two focal lengths for a close look, 1.33 to 1.92 mm

- lens: US6618205B2/embodiment-7
- source: US6618205B2
- example: Embodiment 7, in text.md (Table 7)
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d8 | d11 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.98 | 1.24 | 0.05 | 5.7 | 70.3 |
| 2 | 2.5 | 1.23 | 3.31 | 0.05 | 7.2 | 36.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.245 | d2 | air | asphere |
| 3 | infinity | 0.06 | air | aperture stop |
| 4 | 6.264 | 0.8 | 1.83481 / 42.7 |  |
| 5 | -2.184 | 1.16 | air |  |
| 6 | 22.12 | 0.3 | 1.84666 / 23.8 |  |
| 7 | 1.402 | 1.34 | 1.58913 / 61.2 |  |
| 8 | -2.249 | d8 | air |  |
| 9 | infinity | 1 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 11 | infinity | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 8.3199E-02 | -9.9859E-02 | 8.632E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.33 | mm | 0.012 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.92 | mm | 0.012 | printed | Table 7 |
| m_1 | magnification | position 1 | -0.12 |  | 0.006 | printed | Table 7 |
| m_2 | magnification | position 2 | -0.66 |  | 0.006 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is not printed. At the printed half fields the middle ray reaches 1.37 and 1.37
  in the two positions, as it should for one sensor.
- The powers of ten of the aspheric terms are scattered in the text of the patent office. They were
  put back in order; the equal image height confirms them.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Endoscope objective with two focal lengths for a close look, 1.33 to 1.88 mm

- lens: US6618205B2/embodiment-10
- source: US6618205B2
- example: Embodiment 10, in text.md (Table 10)
- type: endoscope objective
- elements: 7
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
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d10 | d13 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.03 | 1.6 | 0.05 | 5.7 | 70.3 |
| 2 | 2.5 | 0.4 | 3.46 | 0.05 | 7.2 | 38.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.8 |  |
| 2 | 1.091 | 0.34 | air |  |
| 3 | 1.751 | 0.57 | 1.84666 / 23.8 |  |
| 4 | 2.192 | d4 | air | asphere |
| 5 | infinity | 0.06 | air | aperture stop |
| 6 | 13.767 | 1.33 | 1.88300 / 40.8 |  |
| 7 | -1.917 | 0.57 | air |  |
| 8 | 20.953 | 0.45 | 1.84666 / 23.8 |  |
| 9 | 1.609 | 1.15 | 1.58913 / 61.2 |  |
| 10 | -2.573 | d10 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.4204E-02 | -1.1663E-02 | 7.1918E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.33 | mm | 0.012 | printed | Table 10 |
| f_2 | focal length | position 2 | 1.88 | mm | 0.012 | printed | Table 10 |
| m_1 | magnification | position 1 | -0.12 |  | 0.006 | printed | Table 10 |
| m_2 | magnification | position 2 | -0.66 |  | 0.006 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is not printed. At the printed half fields the middle ray reaches 1.36 and 1.41
  in the two positions, as it should for one sensor.
- The powers of ten of the aspheric terms are scattered in the text of the patent office. They were
  put back in order; the equal image height confirms them. At the long end the half field 38.2 gives
  a larger image than in the other tables; it may be a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.

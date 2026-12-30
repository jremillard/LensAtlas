# Laser scanning lens with a diffractive surface, 1 element, 136 mm

- lens: US6094286A/embodiment-3
- source: US6094286A
- example: Embodiment 3, table 4, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 136
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon. A single molded lens whose second face also carries a
diffraction grating. When the printer warms up, the index of the lens falls and the laser becomes
redder; the power of the grating changes the other way, so the focus stays on the drum. The table
runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The two halves of each surface differ: the aspheric terms hold for negative y, the side of the
  laser, and those of the second table for positive y.
- Diffractive surface: it adds the light path in mm that the last table gives, the sum of its
  numbers times y^n, in the first order at 780 nm. A negative number at y² brings light together.

## System

- Object at infinity.
- Stop: 27.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.3642 | 7.7 | 1.402 | element 1, asphere |
| 2 | 198.574 | 131.3 | air | diffractive, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.8054 | -3.26775E-06 | 1.09375E-09 | -2.70818E-13 | 4.17533E-17 |
| 2 | -110.263 | -3.99337E-06 | 8.84428E-10 | -1.89126E-13 | -1.17893E-17 |

Values for positive y, the side away from the laser:

| surface | Ke | A4e | A6e | A8e | A10e |
|---|---|---|---|---|---|
| 1 | -14.1847 | -3.60107e-06 | 1.39181e-09 | -5.07945e-13 | 1.29832e-16 |
| 2 | -89.9542 | -3.68241e-06 | 6.16817e-10 | -1.42807e-13 | -6.18184e-19 |

Diffractive terms of surface 2, in mm of light path at 0.78 µm:

| term | surface 2 |
|---|---|
| x^0 y^2 | -0.0018252 |
| x^0 y^4 | 4.2016e-07 |
| x^0 y^6 | -3.7548e-10 |
| x^0 y^8 | 6.8367e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136 | mm | 0.544 | printed | data of Embodiment 3, table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays along the scan line: the beam lands at 35.6, 71.3, 106.9 mm for 15, 30 and 45
  degrees (136.0 mm times the angle gives 35.6, 71.2 and 106.8 mm), and its focus stays within 1.9
  mm of the drum on both sides.
- The lens also has a power across the scan line, to image the mirror facet onto the drum. The
  patent does not print the radii for that direction. The radii in the table are those along the
  scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser scanning lens with a diffractive surface, 1 element, 136 mm

- lens: US6094286A/embodiment-2
- source: US6094286A
- example: Embodiment 2, table 3, in text.md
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
- Stop: 27.3 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.911 | 7.8 | 1.802 | element 1, asphere |
| 2 | 318.395 | 131.3 | air | diffractive, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -22.8102 | -4.66119E-06 | 1.59106E-09 | -4.98547E-13 | 1.13098E-16 |
| 2 | -94.6473 | -4.71285E-06 | 1.24842E-09 | -3.41971E-13 | 1.39279E-17 |

Values for positive y, the side away from the laser:

| surface | Ke | A4e | A6e | A8e | A10e |
|---|---|---|---|---|---|
| 1 | -18.9458 | -4.90287e-06 | 1.41254e-09 | -4.39029e-13 | 1.10119e-16 |
| 2 | -78.582 | -4.67721e-06 | 9.61537e-10 | -2.5006e-13 | -2.65806e-17 |

Diffractive terms of surface 2, in mm of light path at 0.78 µm:

| term | surface 2 |
|---|---|
| x^0 y^2 | -0.0012257 |
| x^0 y^4 | 4.5423e-07 |
| x^0 y^6 | -4.5625e-10 |
| x^0 y^8 | 1.1027e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136 | mm | 0.544 | printed | data of Embodiment 2, table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays along the scan line: the beam lands at 35.6, 71.3, 106.8 mm for 15, 30 and 45
  degrees (136.0 mm times the angle gives 35.6, 71.2 and 106.8 mm), and its focus stays within 1.8
  mm of the drum on both sides.
- The lens also has a power across the scan line, to image the mirror facet onto the drum. The
  patent does not print the radii for that direction. The radii in the table are those along the
  scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.

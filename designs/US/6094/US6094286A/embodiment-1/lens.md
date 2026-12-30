# Laser scanning lens with a diffractive surface, 1 element, 136 mm

- lens: US6094286A/embodiment-1
- source: US6094286A
- example: Embodiment 1, table 2, in text.md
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
| 1 | 79.3998 | 7.7 | 1.525 | element 1, asphere |
| 2 | 220.976 | 131.1 | air | diffractive, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -19.7428 | -4.04006E-06 | 1.40143E-09 | -6.54101E-13 | 1.56835E-16 |
| 2 | -109.646 | -4.41224E-06 | 9.51528E-10 | -2.67361E-13 | -5.85889E-17 |

Values for positive y, the side away from the laser:

| surface | Ke | A4e | A6e | A8e | A10e |
|---|---|---|---|---|---|
| 1 | -16.7052 | -4.36069e-06 | 1.47141e-09 | -6.14682e-13 | 1.79142e-16 |
| 2 | -86.077 | -4.44281e-06 | 9.34793e-10 | -3.84409e-13 | 3.57417e-17 |

Diffractive terms of surface 2, in mm of light path at 0.78 µm:

| term | surface 2 |
|---|---|
| x^0 y^2 | -0.0015778 |
| x^0 y^4 | 4.148e-07 |
| x^0 y^6 | -3.702e-10 |
| x^0 y^8 | 5.2146e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136 | mm | 0.544 | printed | data of Embodiment 1, table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays along the scan line: the beam lands at 35.6, 71.3, 107.0 mm for 15, 30 and 45
  degrees (136.0 mm times the angle gives 35.6, 71.2 and 106.8 mm), and its focus stays within 2.1
  mm of the drum on both sides.
- The lens also has a power across the scan line, to image the mirror facet onto the drum. The
  patent does not print the radii for that direction. The radii in the table are those along the
  scan line.
- B6e of surface 1 is printed -1.47141E-09. It is corrected here to +1.47141E-09: as printed, the
  focus at 30 degrees would be 185 mm behind the drum; with the plus sign it is 1 mm away, and the
  other three values of B6 of surface 1 in embodiments 1 and 2 are positive too.
- The table was read by an AI from the text of the patent and traced before it was taken.

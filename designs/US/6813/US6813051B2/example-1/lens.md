# Laser scanning lens, 2 elements

- lens: US6813051B2/example-1
- source: US6813051B2
- example: Example 1, Tables 2 and 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 655 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + B3 Y³ + …, with
  Y along the scan line and r the radius in the radius cell. It is measured in the plane parallel to
  the axis.

## System

- Object at infinity.
- Stop: 77.93 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 31 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -696.8, x: infinity | 17.07 | 1.5305 | asphere |
| 2 | toroid | y: -118.882, x: infinity | 171.5 | air | asphere |
| 3 | toroid | y: 2709.2, x: -27.296 | 3.5 | 1.5305 | asphere |
| 4 | toroid | y: 2167.36, x: -16.495 | 100 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 117.64 | -1.2398E-07 | 3.7031E-11 | 3.5715E-15 | 2.7486E-19 | -1.461E-23 | -2.5118E-26 |
| 2 | 2.1136 | 5.7148E-08 | 2.8529E-11 | 6.6969E-15 | 1.2031E-18 | 1.8696E-22 | -8.2308E-28 |
| 3 | -5.5639e+23 | -5.515E-09 | 3.1396E-13 | 1.007E-17 | 2.0204E-22 | 6.9833E-27 | 0 |
| 4 | -961.22 | -1.7564E-09 | -4.5995E-13 | 8.4327E-19 | 5.3773E-22 | 2.3714E-26 | 0 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | B11 | B12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.2106E-06 | 0 | -1.7519E-10 | 0 | -4.8585E-15 | 0 | 3.2796E-19 | 0 | 2.2796E-23 | 0 | -4.267E-28 |
| 4 | -3.515E-08 | 5.0773E-06 | -5.6045E-11 | -1.8382E-10 | 6.6114E-15 | -1.3155E-15 | -7.966E-19 | 1.3928E-19 | 6.5799E-23 | 1.6289E-23 | -2.0341E-27 | 1.0237E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tilt | paraxial image of the turning mirror across the scan line (x), distance from the last surface: it lies on the drum |  | 100 | mm | 1 | printed | Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The term l of surface 3 (B12 here) is printed -4.2670E-26. The power of ten must be -28: then the
  focus across the scan line stays within 1.1 mm of the drum over the whole scan, with -26 it runs
  away by 100 mm.
- The radius of surface 3 across the scan line is printed -27.296 in Table 2 and -27.495 in Table 3.
  The first is taken; it puts the image of the turning mirror nearer to the drum.
- K of surface 3 is so large that the curve along the scan line is almost only given by the aspheric
  terms. Away from the very middle the printed radius does not count, so the paraxial focus along
  the scan line, 96.3 mm, is not the real one.
- The patent prints a magnification of 0.38 across the scan line; the table gives 0.36.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.362:
  the image lies 99.4 mm behind the lens, the drum 100.0 mm.
- Check over the whole scan up to 31 degrees on both sides: along the scan line the focus stays
  within 1.8 mm of the drum. Across it the focus lies between -1.1 and -0.6 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 0.36 and 0.36.
- The table was read by an AI from the text of the patent and traced before it was taken.

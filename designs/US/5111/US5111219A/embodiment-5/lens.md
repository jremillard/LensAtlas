# Laser scanning lens, 1 element, half field 44 degrees

- lens: US5111219A/embodiment-5
- source: US5111219A
- example: Embodiment 5, Tables 9 and 10, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 140.10521
- half_field_deg: 44
- wavelength_um: 0.78
- reading: AI

## Description

A compact f-theta lens for a laser printer, by Canon, made of a single lens with two strongly
aspheric surfaces. Toric surfaces give it a different power across the scan line: there it images
the mirror facet onto the drum, so that a tilted facet does no harm. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: rs(y) = rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸ +
  D10 y¹⁰), with y along the scan line. The patent calls the coefficients A' to E'. It is measured
  in the plane that contains the normal of the curve along the scan line. The radius cell has rs,
  the value on the axis. The formula is a picture in the text of the patent; this one gives its
  printed focus errors across the scan line.

## System

- Object at infinity.
- Stop: 19.61717 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 44 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 22.0311, x: infinity | 5 | 1.57467 | asphere |
| 2 | toroid | y: 27.8182, x: -11.1244 | 128.49907 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.70387 | 3.29505E-07 | -2.46699E-09 | 1.46251E-13 | 1.37547E-17 |
| 2 | -10.4291 | -2.29333E-06 | 5.95537E-10 | -6.16143E-13 | -7.14808E-16 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 0.00359219 | -1.08695e-05 | 2.09015e-08 | -4.08754e-13 | -1.98562e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 140.10521 | mm | 0.56 | printed | data of Embodiment 5, Tables 9 and 10, in text.md |
| h_11deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 11 deg | 26.92541 | mm | 0.05 | printed | Table 10, text.md |
| h_22deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 22 deg | 54.06152 | mm | 0.05 | printed | Table 10, text.md |
| h_33deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 33 deg | 80.98224 | mm | 0.05 | printed | Table 10, text.md |
| h_44deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 44 deg | 107.99953 | mm | 0.05 | printed | Table 10, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Three misprints are corrected with the help of the printed ray table: r2 is 27.8182 instead of
  27.9182 (that also gives the printed focal length), B1 is 3.29505E-7 instead of -3.29505E-7, and
  D2 is -6.16143E-13 instead of 6.16143E-13.
- Focus across the scan line at 0, 11, 22, 33, 44 degrees: the patent prints -0.04, 0.02, 0.17,
  0.44, 1.04 mm, the lens here has -0.04, -0.11, -0.08, 0.24, 0.71 mm.
- Check from 0 to 44 degrees: along the scan line the focus stays within 0.0 mm of the drum. Across
  it the magnification from the mirror to the drum is between 3.81 and 5.64, and the focus lies
  between -0.1 and +0.7 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -5.64: the
  image lies 128.5 mm behind the lens, the drum 128.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

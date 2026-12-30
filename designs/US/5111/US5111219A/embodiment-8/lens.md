# Laser scanning lens, 1 element, half field 44 degrees

- lens: US5111219A/embodiment-8
- source: US5111219A
- example: Embodiment 8, Tables 15 and 16, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -1175.861993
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

- Object at a distance of -88.68663 from surface 1.
- Stop: 56.31337 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 44 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 17.1466, x: infinity | 5 | 1.57467 | asphere |
| 2 | toroid | y: 14.9427, x: -18.9369 | 72.65824 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.08642 | -1.09095E-06 | -1.11624E-09 | 3.67839E-13 | -2.83506E-17 |
| 2 | -2.96849 | -1.19E-06 | -8.41386E-10 | 2.40892E-13 | -1.43905E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 0.0018069 | -2.21157e-06 | 6.54907e-10 | 2.70727e-14 | -1.7473e-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | -1175.861993 | mm | 4.7 | printed | data of Embodiment 8, Tables 15 and 16, in text.md |
| h_11deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 11 deg | 26.44729 | mm | 0.05 | printed | Table 16, text.md |
| h_22deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 22 deg | 53.92038 | mm | 0.05 | printed | Table 16, text.md |
| h_33deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 33 deg | 81.15944 | mm | 0.05 | printed | Table 16, text.md |
| h_44deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 44 deg | 107.99872 | mm | 0.05 | printed | Table 16, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- B1: the patent prints -1.06905E-6. With -1.09095E-6 the printed ray table comes out within 0.005
  mm, except the focus at 44 degrees, which is 0.8 mm off.
- A2': the patent prints 1.8769E-3. With 1.8069E-3 the printed focus errors across the scan line
  come out within 0.2 mm.
- Focus across the scan line at 0, 11, 22, 33, 44 degrees: the patent prints 1.21, 1.10, 0.84, 0.59,
  0.56 mm, the lens here has 1.22, 1.09, 0.79, 0.41, 0.53 mm.
- The light on the turning mirror runs together towards a point 145 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 44 degrees: along the scan line the focus stays within 1.5 mm of the drum. Across
  it the magnification from the mirror to the drum is between 0.72 and 1.24, and the focus lies
  between 0.4 and +1.2 mm from the drum if the line focus stands exactly on the turning point of the
  light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.24: the
  image lies 73.9 mm behind the lens, the drum 72.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

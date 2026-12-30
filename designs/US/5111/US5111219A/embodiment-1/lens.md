# Laser scanning lens, 1 element, half field 44 degrees

- lens: US5111219A/embodiment-1
- source: US5111219A
- example: Embodiment 1, Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 321.11485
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

- Object at a distance of -211.15127 from surface 1.
- Stop: 31.64816 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 44 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 26.9119, x: infinity | 6.17434 | 1.57467 | asphere |
| 2 | toroid | y: 28.8687, x: -15.407 | 108.78799 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.78688 | -2.55176E-06 | -2.88092E-10 | 1.16473E-13 | -2.66441E-18 |
| 2 | -5.79781 | -3.14086E-06 | 5.02452E-11 | 1.78545E-14 | -3.79296E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 0.00195908 | -3.47043e-06 | 3.04509e-09 | -8.74076e-13 | -4.84512e-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 321.11485 | mm | 1.28 | printed | data of Embodiment 1, Tables 1 and 2, in text.md |
| h_11deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 11 deg | 26.82169 | mm | 0.05 | printed | Table 2, text.md |
| h_22deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 22 deg | 53.93793 | mm | 0.05 | printed | Table 2, text.md |
| h_33deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 33 deg | 80.91486 | mm | 0.05 | printed | Table 2, text.md |
| h_44deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 44 deg | 108.09429 | mm | 0.05 | printed | Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- p, the distance from the mirror to the point where the light on it would meet: the patent prints
  292.79943 mm (p/g too was calculated with it). With 242.79943 mm all printed focus errors and
  image heights of the ray table come out to the last digit or nearly; with the printed one the
  focus is 15 mm off.
- C2': the patent prints 3.04609E-9. With 3.04509E-9 the printed focus errors across the scan line
  come out within 0.003 mm.
- Focus across the scan line at 0, 11, 22, 33, 44 degrees: the patent prints 0.09, -0.49, 0.30,
  -0.32, -1.19 mm, the lens here has 0.08, -0.49, 0.30, -0.32, -1.20 mm.
- The light on the turning mirror runs together towards a point 242.799 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 44 degrees: along the scan line the focus stays within 0.4 mm of the drum. Across
  it the magnification from the mirror to the drum is between 2.13 and 3.06, and the focus lies
  between -1.2 and +0.3 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.06: the
  image lies 108.9 mm behind the lens, the drum 108.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

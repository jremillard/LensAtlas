# Laser scanning lens, 1 element, half field 32 degrees

- lens: US5111219A/embodiment-6
- source: US5111219A
- example: Embodiment 6, Tables 11 and 12, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 505.53622
- half_field_deg: 32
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

- Object at a distance of -203.8395 from surface 1.
- Stop: 71.08404 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 32 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 60, x: infinity | 5 | 1.57467 | asphere |
| 2 | toroid | y: 73.3174, x: -27.6158 | 136.16557 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.87781 | -1.84687E-07 | -8.95896E-10 | 2.068E-13 | -3.01247E-17 |
| 2 | -4.34297 | -6.74641E-07 | -7.69111E-10 | 2.34907E-13 | -5.42806E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 0.000343802 | -1.61819e-07 | -3.50099e-11 | 3.10358e-14 | -3.04885e-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 505.53622 | mm | 2.02 | printed | data of Embodiment 6, Tables 11 and 12, in text.md |
| h_8deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 8 deg | 26.92064 | mm | 0.05 | printed | Table 12, text.md |
| h_16deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 16 deg | 53.93273 | mm | 0.05 | printed | Table 12, text.md |
| h_24deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 24 deg | 81.05539 | mm | 0.05 | printed | Table 12, text.md |
| h_32deg | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 32 deg | 108.00432 | mm | 0.05 | printed | Table 12, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Focus across the scan line at 0, 8, 16, 24, 32 degrees: the patent prints 0.02, -0.03, -0.05,
  -0.52, -1.19 mm, the lens here has 0.02, -0.03, -0.05, -0.52, -1.19 mm.
- The light on the turning mirror runs together towards a point 274.924 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 32 degrees: along the scan line the focus stays within 0.3 mm of the drum. Across
  it the magnification from the mirror to the drum is between 1.58 and 1.83, and the focus lies
  between -1.2 and +0.0 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.83: the
  image lies 136.2 mm behind the lens, the drum 136.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

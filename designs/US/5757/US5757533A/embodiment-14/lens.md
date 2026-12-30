# Laser scanning lens, 1 element, 142.228 mm

- lens: US5757533A/embodiment-14
- source: US5757533A
- example: Table 14, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 142.228
- half_field_deg: 42
- wavelength_um: 0.785
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Xerox, made of one lens. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 785 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Surface 1 is made by turning its curve along the scan line about an axis parallel to the scan
  line, at the second radius from the vertex. So its radius across the scan line changes a little
  along it. Surface 2 is made by turning its arc across the scan line about an axis across the scan
  line, at the first radius from the vertex.

## System

- Object at infinity.
- Stop: 45 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 42 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 781.799, x: -76.2938 | 20 | 1.572 | asphere |
| 2 | toroid | y: -89.9582, x: -20.0937 | 140.632 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -355.119 | -8.137584E-08 | 8.479146E-12 | 1.214473E-15 | -4.998007E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 142.228 | mm | 0.569 | printed | data of Table 14, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 42 deg | 105 | mm | 0.4 | printed | the ideal focal length of 143.2394488 mm times the angle; the patent says the lens keeps to it within about 0.2 mm; text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- B: the patent prints 8.4.79146e-12, read as 8.479146e-12.
- The sister patent US5619362A prints the same tables with several lost or added minus signs. The
  ones here give a sharp focus.
- Check from 0 to 42 degrees: along the scan line the focus stays within 0.3 mm of the drum. Across
  it the magnification from the mirror to the drum is between 2.21 and 2.34, and the focus lies
  between -7.7 and +4.3 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.34: the
  image lies 144.9 mm behind the lens, the drum 140.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

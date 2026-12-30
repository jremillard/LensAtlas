# Laser scanning lens, 3 elements, 275.5 mm

- lens: US4882483A/table-1
- source: US4882483A
- example: Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 275.5
- half_field_deg: 32
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Hitachi, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.
- Surface 4 is a toroid with a correction: its height is changed by the values D of the table, and
  by a smooth curve (spline) between them. D grows with the square of the distance across the scan
  line, so it makes the short radius longer towards the ends.

## System

- Object at infinity.
- Stop: 20 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 32 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -47.9 | 3 | 1.712 |  |
| 2 | sphere | infinity | 2.5 | air |  |
| 3 | sphere | -275.7 | 5 | 1.719 |  |
| 4 | toroid | y: -67.5, x: -17.5 | 12.5 | air |  |
| 5 | sphere | infinity | 10 | 1.606 |  |
| 6 | sphere | -78.8 | 336.2325 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 275.5 | mm | 1.1 | printed | Table 1, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 336.8 | mm | 1.35 | printed | Table 1, in text.md |
| f_x | focal length across the scan line (x) |  | 30.7 | mm | 0.123 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- In the patent x is the direction along the scan line and y the one across. Here y is along the
  scan line.
- The mirror stands 20 mm in front of surface 1: S1 = -20.0 in Table 1.
- Without the correction of Table 2 this is the older lens to which the patent compares: its focus
  across the scan line runs away by 120 mm at 32 degrees.
- The text does not say towards which side a positive D moves the surface.
- The printed table of the correction (Shape change of surface 4 in um, added to the toroid) is in
  text.md. It is not part of the prescription here.
- Check of the scan: at 10.67, 21.33 and 32 degrees the beam lands at 51.3, 102.6 and 153.4 mm; the
  focal length times the angle gives 51.2, 102.4 and 153.6 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -10.4: the
  image lies 336.1 mm behind the lens, the drum 336.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

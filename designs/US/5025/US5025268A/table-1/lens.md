# Laser scanning lens, 2 elements

- lens: US5025268A/table-1
- source: US5025268A
- example: Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 29
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Hitachi, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.78 um is
  assumed.
- Surface 4 is a toroid with two corrections: z = toroid + 3e-7 (x y)² + a spline through the values
  of the table. The table makes the two halves of the scan line different, because the beam reaches
  the turning mirror from the side.

## System

- Object at infinity.
- Stop: 25 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 29 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -289.2 | 7.5 | 1.712303 |  |
| 2 | sphere | infinity | 44.5 | air |  |
| 3 | sphere | infinity | 18 | 1.712303 |  |
| 4 | toroid | y: -155.7, x: -49.22 | 412.1757 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | 412.18 | mm | 1.65 | printed | Table 1, in text.md |
| magnification_t | magnification across the scan line from the turning mirror to the drum, absolute value |  | 4.5 |  | 0.25 | printed | text, paragraph 14: substantially 4.5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print the focal length. It is 359.58 mm, calculated.
- In the patent x is the direction along the scan line and y the one across. Here y is along the
  scan line.
- Table 2, first row, last value: printed 0.0500000. The value on the other side is 0.0050000, so a
  zero is probably missing. The table here has the printed number.
- The printed table of the correction (Correction of surface 4 in mm, added to the toroid) is in
  text.md. It is not part of the prescription here.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -4.7: the
  image lies 414.0 mm behind the lens, the drum 412.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser scanning lens, 2 elements

- lens: US5270850A/table-3
- source: US5270850A
- example: Tables 3 and 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Hitachi, made of two lenses. It is the older lens to which
the patent compares its new one. Toric surfaces give it a different power across the scan line:
there it images the mirror facet onto the drum, so that a tilted facet does no harm. The table runs
from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser. The patent prints "80 nm", probably a misprint
  for 780 nm, which is taken here.
- Surface 4 is a toroid with corrections. The text has the formula only as a picture; its constants
  are a = 1.27E-6 and b = 2.99E-7. From the text and from US5025268A of the same company b belongs
  to a term b (x y)². The table gives a further term C that differs between the two halves of the
  scan line.

## System

- Object at infinity.
- Stop: 26.6 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 31 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -993 | 4.8 | 1.719 |  |
| 2 | sphere | 871 | 47.2 | air |  |
| 3 | sphere | infinity | 17.9 | 1.719 |  |
| 4 | toroid | y: -153, x: -47.89 | 305.4 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | 305.4 | mm | 1.22 | printed | Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print the focal length. It is 279.52 mm, calculated.
- In the patent x is the direction along the scan line and y the one across. Here y is along the
  scan line.
- The toroid alone gives the lens near the axis. For the picture across the scan line at large
  angles the formula of the patent page is needed.
- The printed table of the correction (Correction C of surface 4 in um) is in text.md. It is not
  part of the prescription here.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.32: the
  image lies 297.4 mm behind the lens, the drum 305.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

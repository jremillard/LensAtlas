# Laser scanning lens, 4 elements, 191.52 mm

- lens: US4756583A/example-11
- source: US4756583A
- example: Example 11, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 191.52
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of four lenses. Toric surfaces
give it a different power across the scan line: there it images a line focus near the mirror onto
the drum, so that a tilted facet does little harm. The table runs from the turning mirror to the
drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the wavelength of the laser. The patent does not print it; 0.78 um is
  assumed, because the glass 1.51072 is BK7 at 780 nm.

## System

- Object at infinity.
- Stop: 24.03 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -218.512 | 17.65 | 1.63552 |  |
| 2 | toroid | y: infinity, x: 20.6 | 5.46 | air |  |
| 3 | sphere | -267.583 | 9.6 | 1.51072 |  |
| 4 | sphere | -199.64 | 0.6 | air |  |
| 5 | sphere | infinity | 19.11 | 1.68443 |  |
| 6 | toroid | y: -102.54, x: -37.6 | 48.59 | air |  |
| 7 | sphere | infinity | 9.6 | 1.51072 |  |
| 8 | toroid | y: infinity, x: -55.53 | 156.44 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 191.52 | mm | 0.766 | printed | data of Example 11, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 156.44 | mm | 0.626 | printed | data of Example 11, in text.md |
| m_x | magnification across the scan line from the line focus to the drum, absolute value | the image is on the drum | 0.9 |  | 0.15 | printed | data of Example 11, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the laser is first focused to a line 30.6 mm in front of the turning mirror
  (0.16 times the focal length), and the lens images this line on the drum. So dust on the mirror is
  out of focus there. The tilt of the facets is still mostly corrected.
- Check of the scan: at 10, 20 and 30 degrees the beam lands at 33.4, 67.0 and 100.7 mm; the focal
  length times the angle gives 33.4, 66.9 and 100.3 mm.
- Across the scan line the image of the turning mirror lies 212.9 mm behind the lens, with a
  magnification of -1.85. The drum is at 156.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

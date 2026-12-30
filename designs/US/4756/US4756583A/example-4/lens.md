# Laser scanning lens, 3 elements, 134.65 mm

- lens: US4756583A/example-4
- source: US4756583A
- example: Example 4, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.65
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of three lenses. Toric surfaces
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
- Stop: 19.42 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -176.7 | 11.19 | 1.71230 |  |
| 2 | toroid | y: infinity, x: 53.2 | 3.6 | air |  |
| 3 | sphere | -173.952 | 7.5 | 1.51072 |  |
| 4 | sphere | -128.547 | 0.5 | air |  |
| 5 | sphere | infinity | 17 | 1.71230 |  |
| 6 | toroid | y: -76.9, x: -25.5 | 149.28 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 134.65 | mm | 0.539 | printed | data of Example 4, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 149.28 | mm | 0.597 | printed | data of Example 4, in text.md |
| m_x | magnification across the scan line from the line focus to the drum, absolute value | the image is on the drum | 2 |  | 0.15 | printed | data of Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the laser is first focused to a line 16.2 mm in front of the turning mirror
  (0.12 times the focal length), and the lens images this line on the drum. So dust on the mirror is
  out of focus there. The tilt of the facets is still mostly corrected.
- Check of the scan: at 10, 20 and 30 degrees the beam lands at 23.6, 47.2 and 70.9 mm; the focal
  length times the angle gives 23.5, 47.0 and 70.5 mm.
- Across the scan line the image of the turning mirror lies 430.8 mm behind the lens, with a
  magnification of -8.05. The drum is at 149.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

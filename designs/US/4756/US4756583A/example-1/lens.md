# Laser scanning lens, 3 elements, 159.55 mm

- lens: US4756583A/example-1
- source: US4756583A
- example: Example 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 159.55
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
- Stop: 19.9 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -227.748 | 7.46 | 1.71230 |  |
| 2 | toroid | y: infinity, x: 34.87 | 5.12 | air |  |
| 3 | sphere | -168.731 | 10 | 1.60910 |  |
| 4 | sphere | -154.768 | 0.5 | air |  |
| 5 | sphere | infinity | 16.8 | 1.71230 |  |
| 6 | toroid | y: -88.05, x: -26.17 | 175.31 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 159.55 | mm | 0.638 | printed | data of Example 1, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 175.31 | mm | 0.701 | printed | data of Example 1, in text.md |
| m_x | magnification across the scan line from the line focus to the drum, absolute value | the image is on the drum | 1.9 |  | 0.15 | printed | data of Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the laser is first focused to a line 20.7 mm in front of the turning mirror
  (0.13 times the focal length), and the lens images this line on the drum. So dust on the mirror is
  out of focus there. The tilt of the facets is still mostly corrected.
- Check of the scan: at 10, 20 and 30 degrees the beam lands at 27.9, 55.9 and 84.0 mm; the focal
  length times the angle gives 27.8, 55.7 and 83.5 mm.
- Across the scan line the image of the turning mirror lies 710.6 mm behind the lens, with a
  magnification of -12.1. The drum is at 175.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

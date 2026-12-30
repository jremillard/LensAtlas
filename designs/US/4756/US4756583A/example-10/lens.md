# Laser scanning lens, 4 elements, 299.75 mm

- lens: US4756583A/example-10
- source: US4756583A
- example: Example 10, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 299.75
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
- Stop: 50 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -177.221 | 12.96 | 1.71230 |  |
| 2 | toroid | y: infinity, x: 60.68 | 9.09 | air |  |
| 3 | sphere | -714.254 | 14.79 | 1.51072 |  |
| 4 | sphere | -201.889 | 2.01 | air |  |
| 5 | sphere | infinity | 15.94 | 1.71230 |  |
| 6 | toroid | y: -152.654, x: -52.88 | 51.85 | air |  |
| 7 | sphere | infinity | 15 | 1.51072 |  |
| 8 | toroid | y: infinity, x: -154.56 | 278.72 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 299.75 | mm | 1.2 | printed | data of Example 10, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 278.72 | mm | 1.11 | printed | data of Example 10, in text.md |
| m_x | magnification across the scan line from the line focus to the drum, absolute value | the image is on the drum | 1.8 |  | 0.15 | printed | data of Example 10, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the laser is first focused to a line 30.0 mm in front of the turning mirror
  (0.10 times the focal length), and the lens images this line on the drum. So dust on the mirror is
  out of focus there. The tilt of the facets is still mostly corrected.
- Check of the scan: at 10, 20 and 30 degrees the beam lands at 52.3, 104.8 and 157.1 mm; the focal
  length times the angle gives 52.3, 104.6 and 156.9 mm.
- Across the scan line the image of the turning mirror lies 499.5 mm behind the lens, with a
  magnification of -4. The drum is at 278.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

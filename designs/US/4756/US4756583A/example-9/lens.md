# Laser scanning lens, 2 elements, 135.33 mm

- lens: US4756583A/example-9
- source: US4756583A
- example: Example 9, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.33
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of two lenses. Toric surfaces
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
- Stop: 25.93 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -22.3 | 9.89 | 1.71230 |  |
| 2 | sphere | 425 | 10.23 | air |  |
| 3 | sphere | infinity | 22.6 | 1.76591 |  |
| 4 | toroid | y: -87.75, x: -26.5 | 139.27 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 135.33 | mm | 0.541 | printed | data of Example 9, in text.md |
| m_x | magnification across the scan line from the line focus to the drum, absolute value | the image is on the drum | 1.3 |  | 0.15 | printed | data of Example 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Across the scan line the laser is first focused to a line 14.9 mm in front of the turning mirror
  (0.11 times the focal length), and the lens images this line on the drum. So dust on the mirror is
  out of focus there. The tilt of the facets is still mostly corrected.
- Check of the scan: at 10, 20 and 30 degrees the beam lands at 23.5, 47.1 and 70.8 mm; the focal
  length times the angle gives 23.6, 47.2 and 70.9 mm.
- The drum stands 1.3 mm in front of the paraxial focus along the scan line. That evens out the
  field curvature over the scan.
- Across the scan line the image of the turning mirror lies 189.2 mm behind the lens, with a
  magnification of -2.37. The drum is at 139.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser scanning lens with a diffractive surface, 3 elements, 180.31 mm

- lens: US6731417B2/embodiment-1
- source: US6731417B2
- example: First embodiment, Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180.31
- half_field_deg: 33.4
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens, by Pentax, for a printer that writes with two laser beams of different color (680
and 780 nm). A diffractive pattern on one flat face makes both colors land at the same place. Toric
surfaces give it a different power across the scan line: there it images the mirror facet onto the
drum, so that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, one of the two wavelengths.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 780
  nm, first order. A negative C2 focuses. The patent prints only the focal length of the pattern,
  4871.802 mm at 780 nm; C2 = -1/(2 × 4871.802).
- Index at 680 nm: 1.48849 for all three lenses.

## System

- Object at infinity.
- Stop: 55 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 33.4 degrees.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1000 | 8.35 | 1.48617 | asphere |
| 2 | sphere | -270 | 2 | air |  |
| 3 | sphere | infinity | 12.53 | 1.48617 | diffractive |
| 4 | sphere | -154.5 | 86.68 | air |  |
| 5 | toroid | y: -700, x: 28.85 | 5 | 1.48617 |  |
| 6 | sphere | -670 | 85.2 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.4359 | -1.05E-07 | 1.53885E-11 | -1.22494E-15 |

Diffractive surface:

| surface | C2 |
|---|---|
| 3 | -1.026314e-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 180.31 | mm | 0.721 | printed | data of First embodiment, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check from 0 to 33.4 degrees with a ray trace that includes the pattern: the focus along the scan
  line stays within 0.8 mm of the drum, and the beam lands within 0.4 mm of the focal length times
  the angle. Without the pattern the focal length is 186.96 mm.
- The scan width is 210 mm. The angle is half of it divided by the focal length.
- The third embodiment is in this folder too. The second and fourth use the same lenses as the first
  and third.
- Across the scan line the image of the turning mirror lies 77.5 mm behind the lens, with a
  magnification of -0.643. The drum is at 85.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

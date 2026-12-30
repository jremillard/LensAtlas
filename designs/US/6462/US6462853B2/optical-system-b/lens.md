# Laser scanning lens of two plastic lenses, 222 mm

- lens: US6462853B2/optical-system-b
- source: US6462853B2
- example: Optical system B, text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: not given
- half_field_deg: not given
- wavelength_um: not given
- reading: AI

## Description

An f-theta lens for laser printers and copiers, by Ricoh: a thick lens near the turning mirror and a
thin long lens on the way to the drum. The patent is about two slanted glass plates that seal the
mirror and the housing. They keep reflected light away and straighten the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis.
- y runs along the scan line, x across it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: along the scan line the same formula with r = y and the radius y. At each y the curve
  across it is a circle in the plane of the normal. Its radius on surface 3 is Rs(y) = radius x +
  sum of B_n y^n.

## System

- Object at infinity.
- Stop: 52.6 in front of surface 1.
- Entrance pupil diameter: not given. Use 5. No expected value depends on it.
- Field: not given.
- Wavelengths: not given. Use 0.78 um. The index is that of the patent.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -312.6 | 31.4 | 1.524 | first scanning lens |
| 2 | even asphere | -83 | 78 | air |  |
| 3 | toroid | y: -500, x: -47.7 | 3.5 | 1.524 | second scanning lens; asphere, radius in x changes along y |
| 4 | toroid | y: -1000, x: -23.38 | 143.6 | air |  |
| 5 | sphere | infinity |  |  | image, the drum of the printer |

Materials are refractive indices.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.667 | 1.79E-07 | -1.08E-12 | -3.18E-14 | 3.74E-18 |
| 2 | 0.02 | 2.5E-07 | 9.61E-12 | 4.54E-15 | -3.03E-18 |
| 3 | -71.73 | 4.33E-08 | -5.97E-13 | -1.28E-16 | 5.73E-21 |

Change of the radius of surface 3 across the scan line:

| surface | B2 | B4 | B6 | B8 | B10 | B12 |
|---|---|---|---|---|---|---|
| 3 | 0.0016 | -2.32E-07 | 1.6E-11 | -5.61E-16 | 2.18E-20 | -1.25E-24 |


## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beta | lateral magnification across the scan line (x) between the turning mirror and the image plane, size without its sign |  | 1.1 |  | 0.05 | printed | text.md, table of the embodiments 5 to 8: |β| |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). Along y the beam that comes from it is parallel; across
  the scan line the light comes from a line on the mirror.
- Left out: the glass plate of 1.9 mm between mirror and first lens (12 mm from the mirror, slanted)
  and the one of 1.9 to 4 mm behind the second lens (8 mm from it). Their index is not printed, and
  the slant differs in the embodiments 5 to 8.
- Ray trace: |β| is 1.13 on the axis. Along the scan line the picture lies within 0.9 mm of the drum
  up to 40 degrees, across it within 1.9 mm. The light meets the drum at 0.00, 38.74, 77.47, 116.23,
  174.25 mm for 0, 10, 20, 30 and 45 degrees, 221.9 mm times the angle within 0.1 %.
- Optical system A of the patent, a single lens, is left out. Its |β| is right (2.92, printed 2.9),
  but across the scan line its focus wanders by more than 40 mm between the middle and the edge, so
  numbers of the changing radius must be misprinted.
- The table was read by an AI from the text of the patent and traced before it was taken.

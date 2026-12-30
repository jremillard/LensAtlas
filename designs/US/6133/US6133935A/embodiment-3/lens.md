# Laser scanning lens, 2 elements, two different halves

- lens: US6133935A/embodiment-3
- source: US6133935A
- example: Embodiment 3, Table 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 251.05
- half_field_deg: 41.437
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two plastic toric lenses. The two halves are
shaped a little differently, to make good for the wandering reflecting point of the turning polygon.
Toric surfaces give it a different power across the scan line: there it images the mirror facet onto
the drum, so that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The two halves of the lens have different aspheric terms. A4 and so on are for the side U of the
  patent, A4e and so on for the side L of the patent. On that side K is 0.0281781 for surface 2.
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. The radius cell has r, the value on the axis. It is measured
  in the plane that contains the normal of the curve along the scan line. D2s and so on are for the
  side U of the patent, D2e and so on for the side L of the patent.

## System

- Object at a distance of -1115.27 from surface 1.
- Stop: 41.73 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 41.437 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -67.97, x: -29.5 | 9.5 | 1.5242 | asphere |
| 2 | toroid | y: -49.663, x: -22.9 | 7.21 | air | asphere |
| 3 | toroid | y: 46.718, x: -68 | 8.6 | 1.5242 | asphere |
| 4 | toroid | y: 45.398, x: -25.59 | 189.71 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.386489 | 1.1819E-06 | 5.55E-11 | 0 | 0 |
| 2 | 0.0406645 | 1.20604E-06 | 8.0567E-10 | -3E-13 | 1.6306E-16 |
| 3 | -9.1501 | -5.65087E-07 | -8.5E-11 | 3.52382E-14 | -2.32284E-18 |
| 4 | -9.47556 | -1.03507E-06 | 9.461E-11 | -1.30818E-14 | 1.95918E-18 |

Aspheric terms along the scan line on the side L of the patent, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 2 | 1.1631e-06 | 8.3822e-10 | -3e-13 | 1.6306e-16 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.000205789 | 6.14589e-08 | 2e-13 | 0 | 0 | -0.000181005 | 5.19452e-08 | 2.81e-12 | 0 | 0 |
| 3 | 0.00187374 | 1.90851e-06 | 0 | 0 | 0 | 0.00187374 | 1.90851e-06 | 0 | 0 | 0 |
| 4 | 0.000996409 | -4.92908e-07 | 1.2598e-10 | -1.58177e-14 | 7.6398e-19 | 0.000996409 | -4.92908e-07 | 1.2598e-10 | -1.58177e-14 | 7.6398e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 251.05 | mm | 1 | printed | data of Embodiment 3, Table 3, in text.md |
| f1 | focal length of the first lens along the scan line (surfaces 1 and 2) |  | 298.474 | mm | 1.19 | printed | f6 in Table 3, text.md |
| f2 | focal length of the second lens along the scan line (surfaces 3 and 4) |  | 2470.09 | mm | 9.88 | printed | f7 in Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints the small aspheric terms with all their zeros and cuts them off, so B8 of
  surface 2 has one digit only. That is not enough: a change of half a unit in its last digit moves
  the focus along the scan line by up to 60 mm at the edge. The focus errors named below come from
  that.
- The patent calls the aspheric terms B4 to B10.
- B8 of surface 2, side L: the patent prints -0.0000000000008. With -0.0000000000003, as on the side
  U and in embodiment 1, the focus stays near the drum, so that is taken.
- The light on the turning mirror runs together towards a point 1157 mm behind the mirror, so the
  object distance is negative.
- Check over the whole scan up to 41.437 degrees, both sides: along the scan line the focus stays
  within 15.8 mm of the drum. Across it the focus lies between 1.5 and +19.6 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.94 and 3.38.
- Across the scan line the image of the turning mirror lies 209.3 mm behind the lens, with a
  magnification of -3.38. The drum is at 189.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

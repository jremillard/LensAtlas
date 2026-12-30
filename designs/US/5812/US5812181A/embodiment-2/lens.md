# Laser scanning lens, 1 element, two different halves

- lens: US5812181A/embodiment-2
- source: US5812181A
- example: Embodiment 2, Table 3, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 245.1
- half_field_deg: 44.4
- wavelength_um: 0.78
- reading: AI

## Description

A single f-theta lens for a laser printer, by Canon. The two halves of the lens are shaped
differently, to make good for the wandering reflecting point of the turning polygon. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The two halves of the lens have different aspheric terms. A4 and so on are for the side where Y is
  positive, A4e and so on for the side where Y is negative. On that side K is -29.6137 for surface
  1, 6.17315 for surface 2.
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. The radius cell has r, the value on the axis. It is measured
  in the plane that contains the normal of the curve along the scan line. D2s and so on are for the
  side where Y is positive, D2e and so on for the side where Y is negative.

## System

- Object at a distance of -1114 from surface 1.
- Stop: 56.4 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 44.4 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 236.96067, x: -54.04 | 20 | 1.525 | asphere |
| 2 | toroid | y: -273.49705, x: -21.0987 | 193.6 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -39.2765 | -2.29931E-07 | 2.44994E-11 | -3.32712E-15 | 1.8321E-19 |
| 2 | 6.85652 | -2.43684E-07 | 3.09092E-12 | 3.43435E-16 | -3.13106E-19 |

Aspheric terms along the scan line on the side where Y is negative, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 1 | -2.76527e-07 | -1.03896e-11 | 3.56908e-15 | -1.40941e-19 |
| 2 | -2.38536e-07 | -1.92685e-11 | -1.99736e-15 | 8.63803e-20 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000167285 | -2.69495e-07 | 1.66221e-10 | -4.34965e-14 | 3.97597e-18 | 0.000106362 | -1.62579e-07 | 8.60626e-11 | -1.80019e-14 | 1.0683e-18 |
| 2 | 4.14887e-05 | -3.42534e-08 | 5.67129e-12 | 1e-15 | -3e-19 | 4.14887e-05 | -3.42534e-08 | 5.67129e-12 | 1e-15 | -3e-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 245.1 | mm | 0.98 | printed | data of Embodiment 2, Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print where the light on the mirror runs together. The distance here was
  calculated from the printed place of the drum, 193.6 mm behind the lens.
- The patent prints the change of the radius of surface 2 only once, for both halves.
- The patent calls the aspheric terms k and B4 to B10.
- The light on the turning mirror runs together towards a point 1170.4 mm behind the mirror, so the
  object distance is negative.
- Check over the whole scan up to 44.4 degrees, both sides: along the scan line the focus stays
  within 3.2 mm of the drum. Across it the focus lies between -0.9 and +19.1 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.49 and 2.77.
- Across the scan line the image of the turning mirror lies 212.7 mm behind the lens, with a
  magnification of -2.77. The drum is at 193.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

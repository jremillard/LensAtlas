# Laser scanning lens, 2 elements, two different halves

- lens: US6133935A/embodiment-2
- source: US6133935A
- example: Embodiment 2, Table 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 250.45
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
  patent, A4e and so on for the side L of the patent. On that side K is 0.371585 for surface 2.
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. The radius cell has r, the value on the axis. It is measured
  in the plane that contains the normal of the curve along the scan line. D2s and so on are for the
  side U of the patent, D2e and so on for the side L of the patent.

## System

- Object at a distance of -1112.839 from surface 1.
- Stop: 44.1614 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 41.437 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -62.49, x: -29.5 | 8.5 | 1.524 | asphere |
| 2 | toroid | y: -55.58, x: -22.99 | 1 | air | asphere |
| 3 | toroid | y: 43, x: -67.76 | 9.5 | 1.524 | asphere |
| 4 | toroid | y: 49, x: -25.31 | 193.578 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.70908 | -5.02842E-07 | 3.567E-10 | 8.14452E-14 | 0 |
| 2 | 0.36798 | -1.38321E-08 | 1.43597E-09 | -7E-13 | 3.1129E-16 |
| 3 | -5.21726 | -5.31432E-07 | -9.1E-11 | 3.63464E-14 | -2.11543E-18 |
| 4 | -6.02921 | -9.26641E-07 | 7.308E-11 | -9.05847E-15 | 2.11074E-18 |

Aspheric terms along the scan line on the side L of the patent, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 2 | -1.05792e-07 | 1.62157e-09 | -8e-13 | 3.49471e-16 |

Change of the radius or curvature across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.000167982 | 6.18943e-08 | 0 | 0 | 0 | -0.000148743 | 6.34312e-08 | 0 | 0 | 0 |
| 3 | 0.00201954 | 1.24093e-06 | 8.935e-10 | -4.01765e-13 | 5.61549e-17 | 0.00201954 | 1.24093e-06 | 8.935e-10 | -4.01765e-13 | 5.61549e-17 |
| 4 | 0.00099252 | -4.01812e-07 | 4.964e-11 | 5.33838e-15 | -1.16871e-18 | 0.00099252 | -4.01812e-07 | 4.964e-11 | 5.33838e-15 | -1.16871e-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 250.45 | mm | 1 | printed | data of Embodiment 2, Table 2, in text.md |
| f1 | focal length of the first lens along the scan line (surfaces 1 and 2) |  | 673.942 | mm | 2.7 | printed | f6 in Table 2, text.md |
| f2 | focal length of the second lens along the scan line (surfaces 3 and 4) |  | 433.728 | mm | 1.73 | printed | f7 in Table 2, text.md |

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
- The light on the turning mirror runs together towards a point 1157 mm behind the mirror, so the
  object distance is negative.
- Check over the whole scan up to 41.437 degrees, both sides: along the scan line the focus stays
  within 31.9 mm of the drum. Across it the focus lies between 3.2 and +20.5 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 2.84 and 3.53.
- Across the scan line the image of the turning mirror lies 214.1 mm behind the lens, with a
  magnification of -3.53. The drum is at 193.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

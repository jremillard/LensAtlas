# Laser scanning lens for 780 nm, a single plastic lens, f = 149.95 mm, 12 mm thick

- lens: US6831764B2/table-4
- source: US6831764B2
- example: table 4, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 149.95
- half_field_deg: 40.9
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of one single plastic lens. Along the scan line
both faces are aspheres. Across it nearly all the power is on the exit face, and its radius there
changes from the middle to the ends of the lens. So the scan line stays straight even if the lens
sits a little off. The table runs from the polygon mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Across the scan line (XZ plane) surface 2 is a circle whose radius changes with y:
  r(y) = r (1 + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸ + D10 y¹⁰), with r the printed radius at y = 0. The
  coefficients differ on the two sides of the axis: s is the side of the laser, e the other side.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 35.28 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 166.422, x: -324.535 | 12 | 1.52420 | plastic, asphere |
| 2 | toroid | y: -145.261, x: -17.2326 | 145.84 | air | sagittal radius changes with y, asphere |
| 3 | sphere | infinity |  |  | image |

Radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.000206887 | -1.16122E-07 | 1.1976E-11 | 4.3217E-14 | -1.76447E-17 | 0.00016127 | 6.2932E-09 | -9.63198E-11 | 6.32998E-14 | -8.02029E-18 |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -43.6569 | -1.43326E-06 | 1.00901E-09 | -7.89881E-13 | 1.30105E-16 |
| 2 | 10.2053 | -8.85942E-07 | 3.1847E-10 | 1.61838E-14 | -1.45243E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 149.95 | mm | 0.6 | printed | Table 4 in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 145.84 | mm | 0.8 | printed | Table 4 in text.md |
| height | height of the chief ray on the drum along the scan line | 40.9 deg | 107 | mm | 0.5 | printed | Table 4 in text.md, half of the scanning width W |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables print the index 1.53064 and the Abbe number 55.5 for the d line. Table 6 gives 1.5242
  for the lens of Table 1, which is the index at the 780 nm of the laser. All five lenses then have
  the printed focal length within 0.01 mm, so 1.5242 is used for all.
- The stop is the polygon mirror, at the printed distance e1. The light goes straight on here,
  without the fold.
- The scan is linear: at 10, 20, 30 and 40.9 degrees the beam lands at 26.14, 52.33, 78.55, 107.08
  mm; the focal length times the angle gives 26.17, 52.34, 78.51, 107.04 mm. This also proves the
  asphere terms along the scan line.
- Across the scan line the mirror facet is imaged with a magnification of about -3.38. On the axis
  its paraxial image lies 161.9 mm behind the lens, 16 mm behind the drum. The patent does not say
  more about this.
- The changing radius across the scan line is in a table of its own, because the aspheric table
  holds only the terms along y. Laser side and other side: the direction of y is not defined in the
  text.
- The table was read by an AI from the text of the patent and traced before it was taken.

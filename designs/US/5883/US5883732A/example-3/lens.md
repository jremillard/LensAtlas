# Laser scanning lens, 1 element, close to the mirror

- lens: US5883732A/example-3
- source: US5883732A
- example: Example 3, Tables 2, 6 and the next, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- wavelength_um: 0.78
- reading: AI

## Description

A single small f-theta lens for a laser printer, by Seiko Epson, only 30 mm behind the turning
polygon. Its curvature across the scan line changes along it. Toric surfaces give it a different
power across the scan line: there it images the mirror facet onto the drum, so that a tilted facet
does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r'(Y) = 1/r + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸
  + D10 Y¹⁰, with Y along the scan line and r the value in the radius cell. The patent prints the
  curvature 1/r as U and calls the coefficients A to E. The radius is measured in the plane parallel
  to the axis.

## System

- Object at a distance of -209.62 from surface 1.
- Stop: 30 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 18.167, x: 25.352398 | 6 | 1.57800 | asphere |
| 2 | toroid | y: 17.139, x: -30.748416 | 114 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.191 | -2.4074E-06 | -3.2387E-10 | 9.2043E-14 | -2.2206E-17 |
| 2 | -5.5897 | -2.9273E-06 | 9.1596E-11 | 6.067E-15 | -4.2985E-17 |

Change of the radius or curvature across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 1 | 0.00037185 | -1.0114e-06 | 1.7734e-09 | -1.5609e-12 | 5.2925e-16 |
| 2 | 0.00046564 | -9.6765e-07 | 1.5423e-09 | -1.2334e-12 | 3.7693e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 114 | mm | 0.6 | printed | data of the first example, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The place where the light on the mirror would meet was calculated from the printed data of the
  collimator and the cylinder lens in front of the mirror. These lenses are not in the table here.
- Example 4 of the patent is left out: its aspheric terms along the scan line are not printed, and
  without them the focus is 30 mm off at 40 degrees.
- The light on the turning mirror runs together towards a point 239.62 mm behind the mirror, so the
  object distance is negative.
- Check over the whole scan up to 40 degrees, both sides: along the scan line the focus stays within
  1.9 mm of the drum. Across it the focus lies between -1.4 and +4.9 mm from the drum if the line
  focus stands exactly on the turning point of the light, and the magnification from the mirror to
  the drum is between 3.61 and 3.81.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -3.7: the
  image lies 115.4 mm behind the lens, the drum 114.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

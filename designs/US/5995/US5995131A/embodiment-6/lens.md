# Laser scanning lens, 2 elements, half field 41 degrees

- lens: US5995131A/embodiment-6
- source: US5995131A
- example: Embodiment 6, Table 6, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 41
- wavelength_um: 0.78
- reading: AI

## Description

A compact f-theta lens for a laser printer, by Canon: a weak round meniscus and a toric lens of
plastic. The radius of the toric lens across the scan line changes along it. Toric surfaces give it
a different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has r, the value on the axis.

## System

- Object at a distance of -303.2 from surface 1.
- Stop: 36.4 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 41 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -260.4 | 5.3 | 1.5242 |  |
| 2 | sphere | -150.9 | 2.5 | air |  |
| 3 | toroid | y: 62.3341, x: -21.1003 | 7.8 | 1.5242 | asphere |
| 4 | toroid | y: 86.855, x: -11.5 | 122 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -9.37019 | -1.4761E-06 | 3.46212E-10 | -1.18693E-13 | 1.7153E-17 |
| 4 | -18.3238 | -1.86679E-06 | 3.86512E-10 | -1.22439E-13 | 1.09562E-17 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | 0.00247 | -1.38e-06 | -1.76e-09 | 1.7e-12 | -4e-16 |
| 4 | 0.00096116 | -8.93747e-07 | 2.33314e-10 | 1.3081e-15 | -7.9773e-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the round lens (surfaces 1 and 2) |  | 673.6 | mm | 2.69 | printed | f6 in Table 6, text.md |
| f2 | focal length of the toric lens along the scan line (surfaces 3 and 4) |  | 379.7 | mm | 1.52 | printed | f7 in Table 6, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 122 | mm | 1.46 | printed | Sk in Table 6, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent calls the aspheric terms B4 to B10.
- The patent moves the two lenses by 0.2 mm along the scan line towards the light source and turns
  the toric lens by 36 minutes about the middle of surface 3. The table here has them centered.
- B4 to B10, the radii and distances are the same as in embodiment 4; only the change of the radius
  across the scan line differs.
- At 41 degrees the ray lands 107.6 mm from the middle of the line.
- The light on the turning mirror runs together towards a point 339.6 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 41 degrees: along the scan line the focus stays within 0.6 mm of the drum. Across
  it the magnification from the mirror to the drum is between 1.90 and 2.43, and the focus lies
  between -4.9 and +6.1 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.43: the
  image lies 128.2 mm behind the lens, the drum 122.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser scanning lens, 2 elements, half field 56.2 degrees

- lens: US7057781B2/embodiment-4
- source: US7057781B2
- example: Embodiment 4, Table 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 56.2
- wavelength_um: 0.78
- reading: AI

## Description

A very compact f-theta lens for a laser printer, by Canon. Both lenses are toric, and their radius
across the scan line changes along it, differently on the two sides of the axis. Toric surfaces give
it a different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(Y) = Rs (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with Y along the scan line. It is measured in the plane that contains the normal of the
  curve along the scan line. The radius cell has Rs, the value on the axis.
- Y is positive on the side of the light source. D2s to D10s are for that side, D2e to D10e for the
  other one. The same goes for the aspheric terms: A4 to A16 are for the side of the light source.

## System

- Object at a distance of -740.5 from surface 1.
- Stop: 10.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 56.2 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -29.3818, x: -10 | 6.5 | 1.5242 | asphere |
| 2 | toroid | y: -20.3902, x: -34.0487 | 7 | air | asphere |
| 3 | toroid | y: 181.175, x: -145.384 | 6 | 1.5242 | asphere |
| 4 | toroid | y: 109.124, x: -10.1586 | 100 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.56127 | 3.46799E-06 | -3.88326E-08 | -1.69126E-11 | 0 | 0 | 0 |
| 2 | -0.458105 | 5.23719E-06 | 4.24069E-09 | -1.03668E-10 | -4.5092E-14 | 0 | 0 |
| 3 | 3.302 | -1.40815E-05 | 1.39028E-08 | -2.70376E-12 | -2.01028E-15 | 7.98511E-19 | 0 |
| 4 | -2.67018 | -2.05919E-05 | 2.40423E-08 | -2.57935E-11 | 2.08929E-14 | -8.21491E-18 | 1.0492E-21 |

Aspheric terms on the side away from the light source (y negative), in place of A4 to A16 above:

| surface | A4e | A6e | A8e | A10e | A12e | A14e |
|---|---|---|---|---|---|---|
| 1 | 3.46799e-06 | -3.88326e-08 | -1.69126e-11 | 0 | 0 | 0 |
| 2 | 3.80632e-06 | 1.57616e-08 | -1.35127e-10 | -8.6147e-15 | 0 | 0 |
| 3 | -1.65397e-05 | 1.75643e-08 | -5.0898e-12 | -1.97081e-15 | 7.43665e-19 | 0 |
| 4 | -2.20596e-05 | 2.59829e-08 | -2.83873e-11 | 2.26898e-14 | -8.49511e-18 | 5.13604e-22 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0125034 | -1.59847e-05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0.0244316 | 0.000301254 | -5.09022e-06 | 3.02969e-08 | 0 | -0.0119444 | 0.000119052 | -5.55955e-07 | 9.55402e-10 | 0 |
| 3 | 0.0270772 | -3.78298e-05 | 4.83905e-09 | 6.44567e-12 | 0 | -0.000278396 | -2.23986e-08 | -3.02581e-10 | 7.6975e-14 | 0 |
| 4 | 0.00113893 | -2.39698e-06 | 2.94221e-09 | -1.53647e-12 | 2.47019e-16 | 0.00173652 | -4.63401e-06 | 6.45127e-09 | -3.98875e-12 | 7.35411e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 56.2 deg | 107 | mm | 1.07 | printed | half of the scanning width W, in Table 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent calls the aspheric terms B4 to B16.
- The light on the turning mirror runs together towards a point 751.00 mm behind the mirror (S in
  the patent), so the object distance is negative.
- The printed fθ coefficient is 109 mm for each radian; 107 mm then belong to 56.2 degrees.
- Check of the powers: the patent prints 0.04432 across the scan line; the lens has 0.04432.
- Check over the whole scan, both sides: along the scan line the focus stays within 4.3 mm of the
  drum. Across it the magnification from the mirror to the drum stays between 2.70 and 4.04, and the
  focus is between -6 and +28 mm from the drum if the line focus is exactly on the turning point of
  the light. A shift of the line focus of up to 1.7 mm would make that good. The facet of a real
  polygon moves by about that much while it turns, probably the reason why the two halves of the
  lens differ.
- Across the scan line the image of the turning mirror lies 127.6 mm behind the lens, with a
  magnification of -4.04. The drum is at 100.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

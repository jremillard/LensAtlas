# Laser scanning lens, 2 elements, half field 56.2 degrees

- lens: US7057781B2/embodiment-1
- source: US7057781B2
- example: Embodiment 1, Table 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108.34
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

- Object at infinity.
- Stop: 10.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 56.2 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -26.4814, x: -10 | 6.5 | 1.5242 | asphere |
| 2 | toroid | y: -19.7526, x: -22.9499 | 7.12 | air | asphere |
| 3 | toroid | y: 84.7991, x: 110.239 | 6.6 | 1.5242 | asphere |
| 4 | toroid | y: 82.5696, x: -12.1165 | 103.28 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.49902 | 2.62745E-05 | -5.63823E-08 | 0 | 0 | 0 | 0 |
| 2 | -0.811549 | 1.30249E-05 | 3.59039E-08 | -9.03558E-11 | 0 | 0 | 0 |
| 3 | -8.42997 | -1.54001E-05 | 1.37412E-08 | -2.69944E-12 | -2.15513E-15 | 7.93243E-19 | 0 |
| 4 | -0.826049 | -2.19243E-05 | 2.45322E-08 | -2.67301E-11 | 2.10166E-14 | -8.3595E-18 | 1.04822E-21 |

Aspheric terms on the side away from the light source (y negative), in place of A4 to A16 above:

| surface | A4e | A6e | A8e | A10e | A12e | A14e |
|---|---|---|---|---|---|---|
| 1 | 2.62745e-05 | -5.63823e-08 | 0 | 0 | 0 | 0 |
| 2 | 1.22213e-05 | 4.20274e-08 | -9.98223e-11 | 0 | 0 | 0 |
| 3 | -1.71719e-05 | 1.72463e-08 | -4.67025e-12 | -1.99776e-15 | 7.71718e-19 | 0 |
| 4 | -2.31502e-05 | 2.67547e-08 | -2.92126e-11 | 2.29436e-14 | -8.50899e-18 | 6.12529e-22 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0263067 | 0 | 0 | 0 | 0 | -2.31826e-05 | 0 | 0 | 0 | 0 |
| 2 | 0.0147722 | 0.00030883 | -1.73594e-06 | 8e-09 | 0 | -0.00734807 | 3.58156e-05 | 1.37598e-09 | -4.33909e-10 | 7.8259e-13 |
| 3 | -0.00199425 | 1.75886e-06 | 3.46396e-09 | -5.68302e-12 | 2.59258e-15 | 0.0121554 | -4.04597e-05 | 2.65384e-08 | 8.828e-11 | -7.9057e-14 |
| 4 | 0.000877097 | -1.64862e-07 | -5.74619e-10 | 2.7648e-13 | 1.07548e-17 | 0.00147125 | -1.76419e-06 | 3.06914e-10 | 6.59775e-13 | -1.93463e-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 108.34 | mm | 0.433 | printed | data of Embodiment 1, Table 1, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 56.2 deg | 107 | mm | 1.07 | printed | half of the scanning width W, in Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent calls the aspheric terms B4 to B16.
- The printed fθ coefficient is 109 mm for each radian; 107 mm then belong to 56.2 degrees.
- Check of the powers: the patent prints 0.04599 across the scan line; the lens has 0.04599.
- Check over the whole scan, both sides: along the scan line the focus stays within 1.7 mm of the
  drum. Across it the magnification from the mirror to the drum stays between 2.78 and 3.98, and the
  focus is between -13 and +16 mm from the drum if the line focus is exactly on the turning point of
  the light. A shift of the line focus of up to 1.7 mm would make that good. The facet of a real
  polygon moves by about that much while it turns, probably the reason why the two halves of the
  lens differ.
- Across the scan line the image of the turning mirror lies 118.0 mm behind the lens, with a
  magnification of -3.95. The drum is at 103.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

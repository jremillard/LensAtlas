# Laser scanning mirror, one aspheric mirror, half field 34.8 degrees

- lens: US5812298A/example-15
- source: US5812298A
- example: Example 15, Table 6, in text.md
- type: laser scanning mirror
- elements: 1
- surfaces: toroid or cylinder, even asphere, mirror, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 34.8
- wavelength_um: 0.78
- reading: AI

## Description

The whole f-theta optics of a laser printer in one long mirror, by Fuji Xerox. The curve along the
scan line makes the light point run evenly; the radius across it changes along the mirror, so that
the light stays sharp from end to end and the face of the polygon is imaged onto the drum. A mirror
works alike for all colors and can be molded in one piece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere). With K = -1 it is a
  parabola, as in the patent.
- The radius across the scan line changes along it: Rs(Y) = Rs (1 + D2 Y² + D4 Y⁴ + D6 Y⁶), with Y
  along the scan line. The radius cell has Rs, the value on the axis. The radius is measured in the
  plane parallel to the axis. The patent prints Rs(Y) = a_0 + a_2 Y² + a_4 Y⁴ + a_6 Y⁶; D2, D4 and
  D6 are a_2/a_0, a_4/a_0 and a_6/a_0.
- After a mirror the light runs against z, so the thickness is negative.

## System

- Object at infinity.
- Stop: 106 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 34.8 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um. It is an assumption; a mirror works alike for all
  colors.
- Image: surface 2, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -330, x: -139.538 | -204 | mirror | the only optical element |
| 2 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 1 | -1 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 |
|---|---|---|---|
| 1 | -7.8833723E-06 | 6.2943428E-11 | -2.3500408E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d | distance from the mirror to the drum, taken as the place where the light of the printed beam is sharp along the scan line | field 0 deg | 204 | mm | 1 | printed | L_0 - L_m, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning point of the light on the polygon. The light goes straight on here, and
  the scan angle is the field angle. The mirror sends the light back; in the real scanner it is
  tilted a little, so that the light passes above the polygon. The patent does not print that angle.
- The beam in front of the polygon spreads along the scan line from a point 755.932 mm in front of
  the turning point (S = -755.932 in the patent). Across it, it has a line focus on the polygon.
- Printed numbers of the mirror: R_t 330, a_0 139.538, a_2 -0.00110003, a_4 8.783E-09, a_6
  -3.2792E-13. The patent prints the radii of this example with the other sign: a hollow mirror is
  positive there.
- Check with a ray trace that includes all terms, from the middle to the end of the line, with the
  printed convergence: along the scan line the focus is 2.2 mm in front of the drum to 0.1 mm behind
  it, across it 4.1 mm in front of the drum to 0.1 mm behind it. The beam lands 108.0 mm from the
  middle at the end of the line.
- The three examples of Table 6 are headed 11, 12 and 13 in the text once more; they are 14, 15 and
  16.
- The table was read by an AI from the text of the patent and traced before it was taken.

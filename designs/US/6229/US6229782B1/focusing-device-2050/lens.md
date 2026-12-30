# Optical disc head of one piece of glass, cone and two mirrors

- lens: US6229782B1/focusing-device-2050
- source: US6229782B1
- example: Paragraphs 96 to 121 in text.md
- type: optical disc objective
- elements: 1
- surfaces: odd asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.65
- reading: AI

## Description

A flat piece of glass that takes the place of an objective lens in a flying head for very dense
discs. A parallel beam enters through a dent with the shape of a cone and spreads into a ring. A
flat mirror at the bottom sends the ring back up to a curved mirror ring, and this one focuses it
into a small foot of the glass at the bottom. The light arrives from very steep angles and inside
glass, so the aperture is above 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 0.6 mm
  for drawings.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | odd asphere | infinity | 0.9 | 1.8369 | cone, dent in the glass, element 1 |
| 2 | sphere | infinity | -1.5 | mirror | flat mirror ring |
| 3 | odd asphere | infinity | 1.64 | mirror | curved mirror ring |
| 4 | sphere | infinity |  |  | image |

The material is the refractive index at 650 nm.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.92953E+00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 3.028695E-01 | 1.664258E-01 | 3.07397E-02 | 7.100797E-03 | 1.838372E-03 | 5.08263E-04 | 1.425336E-04 | 3.580936E-05 | 7.708509E-06 | 1.617265E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the vertex of surface 3 to the point where a real ray meets the axis | ray 0.15 mm from the axis in front of surface 1 | 1.64 | mm | 0.0005 | printed | paragraphs 97, 98 and 121 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed terms are the optimized ones after six steps. The rays inside the glass must run at
  33.7 degrees to the axis, as printed. Then all rays meet within 0.0002 mm of a point 0.14 mm below
  the flat mirror, the printed height of the foot.
- The angle of the cone is not printed for this example. The patent names 20 to 30 degrees between
  the cone and the axis; 27.396 degrees is calculated so that the rays run at 33.7 degrees in the
  glass.
- The glass is SF57 from Schott, printed as "about 1.8"; 1.8369 is its known index at 650 nm.
- The tip of the cone is 0.6 mm deep. Its depth is measured here from the vertex of the curved
  mirror, 1.5 mm above the flat one. The place of the tip does not change the focus, because all
  rays run in one direction after the cone.
- The cone is given by the term A1, the curved mirror by A1 to A10 in the distance from the axis.
  The vertex of the curved mirror lies in the dent and does not exist as glass.
- The text also describes a head eight times smaller, with an aperture of 1.587. Its curved face is
  not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

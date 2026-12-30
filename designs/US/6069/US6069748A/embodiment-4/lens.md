# Laser line lens, single plastic element, conic and convex cylinder

- lens: US6069748A/embodiment-4
- source: US6069748A
- example: Fourth embodiment, table 4, in text.md
- type: laser line generator
- elements: 1
- surfaces: toroid or cylinder, conic
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.4035
- wavelength_um: 0.65
- reading: AI

## Description

A single lens that turns the light of a laser diode into a straight line of light, for example for
construction work. It is made of plastic (Lexan). The first surface makes the light parallel; the
cylinder on the second surface spreads it in one direction, after a crossing close behind the
lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Refractive index is at 650 nm.
- Conic: z = c r² / (1 + sqrt(1 - (1+K) c² r²)), with c = 1/radius.
- y runs along the line of light, x across it.

## System

- Object at a distance of 3.7892 from surface 1. It is the laser diode.
- Numerical aperture at the object 0.4035.
- Field: not given in the text.
- Stop: surface 1.
- Image: the last surface, plane. It lies 10 mm behind the lens; the light goes on as a line.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 2.20138 | 2 | 1.580966 | element 1, stop |
| 2 | toroid | y: -3.18, x: infinity | 10 | air |  |
| 3 | sphere | infinity |  |  | image |

| surface | K |
|---|---|
| 1 | -2.499420 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the line (y) | 2.5933 | mm | 0.0104 | printed | table 4, EFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays from the laser: in x the light leaves parallel within 0.000 degrees up to a
  numerical aperture of 0.4. In y rays that start with a sine of 0.1, 0.2, 0.3 and 0.4 leave at 4,
  9, 16, 39 degrees, so the light spreads into a line.
- The table was read by an AI from the text of the patent and traced before it was taken.

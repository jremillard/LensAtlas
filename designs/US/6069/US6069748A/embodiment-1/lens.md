# Laser line lens, single glass element, with a toroid

- lens: US6069748A/embodiment-1
- source: US6069748A
- example: First embodiment, table 1, in text.md
- type: laser line generator
- elements: 1
- surfaces: toroid or cylinder, conic
- materials: catalog glass
- configurations: 1
- object: finite
- numerical_aperture: 0.4035
- wavelength_um: 0.65
- reading: AI

## Description

A single lens that turns the light of a laser diode into a straight line of light, for example for
construction work. It is made of SF5 glass. One surface does all: across the line it makes the
light parallel, along the line it spreads it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Conic: z = c r² / (1 + sqrt(1 - (1+K) c² r²)), with c = 1/radius. For the toroid the conic is
  the curve in the plane x, z, with r = x. It is turned about a line parallel to x with the radius
  y.
- y runs along the line of light, x across it.

## System

- Object at a distance of 3.3 from surface 1. It is the laser diode.
- Numerical aperture at the object 0.4035.
- Field: not given in the text.
- Stop: surface 2.
- Image: the last surface, plane. It lies 10 mm behind the lens; the light goes on as a line.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -3.3, x: 2.20138 | 1 | SF5 (Schott) | element 1 |
| 2 | sphere | infinity | 10 | air | stop |
| 3 | sphere | infinity |  |  | image |

| surface | K |
|---|---|
| 1 | -2.779168 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the line (y) | -4.9469 | mm | 0.0198 | printed | table 1, EFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays from the laser: in x the light leaves parallel within 0.015 degrees up to a
  numerical aperture of 0.4. In y rays that start with a sine of 0.1, 0.2, 0.3 and 0.4 leave at
  10, 19, 30, 42 degrees, so the light spreads into a line.
- In y the first surface is a circle around the laser, so the light meets it at a right angle
  everywhere and the quality of the line does not depend on the angle.
- The table was read by an AI from the text of the patent and traced before it was taken.

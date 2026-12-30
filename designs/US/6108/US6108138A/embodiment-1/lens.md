# Beam shaper for a diode laser, one plastic element with toroids

- lens: US6108138A/embodiment-1
- source: US6108138A
- example: First specific embodiment, in text.md
- type: beam shaper
- elements: 1
- surfaces: toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

A tiny plastic lens (PMMA), by Philips, that sits 80 micrometers in front of a diode laser. The
light of such a laser is wide in one direction and narrow in the other. The lens makes the wide
direction narrower, so that a round beam enters the optics of a disc player. It has to stand still
within a micrometer or two, so it is glued to the laser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- The patent gives curvatures; the radii here are 1/curvature.
- x is the direction in which the light of the laser is narrow, y the one in which it is wide.
- Refractive index is at the wavelength of the laser, which the text does not name; 780 nm is
  assumed.

## System

- Object at a distance of 0.08 from surface 1. It is the facet of the laser.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image: the last surface, plane. It is virtual and lies in front of the last lens surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -0.032 | 1.16 | 1.483 | element 1 |
| 2 | toroid | y: -1.362398, x: -1.156069 | -1.243 | air |  |
| 3 | sphere | infinity |  |  | image, virtual |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| df | distance between the image in x and in y |  | 0 | mm | 0.01 | printed | text: no unwanted astigmatism |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens widens the narrow direction by its index n and narrows the wide one by 1/n. The text
  names numerical apertures of about 0.13 (x) and 0.40 (y) at the laser and 0.20 behind the lens.
- Both directions seem to come from one point: -1.2437 mm (x) and -1.2418 mm (y) in front of the
  last surface, calculated from the printed curvatures. So the beam leaves without astigmatism.
- Seen from the laser, surface 1 is hit in x at the distance R (1 + n) = 0.0795 mm. There a circle
  bends light without spherical aberration.
- The table was read by an AI from the text of the patent and traced before it was taken.

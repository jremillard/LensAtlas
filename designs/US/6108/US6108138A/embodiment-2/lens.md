# Beam shaper for a diode laser, one plastic element with toroids

- lens: US6108138A/embodiment-2
- source: US6108138A
- example: Second specific embodiment, in text.md
- type: beam shaper
- elements: 1
- surfaces: toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

A plastic lens (polycarbonate), by Philips, in front of the window of a diode laser. It turns the
oval light cone of the laser, with numerical apertures of 0.10 and 0.20, into a round one of 0.15
for the optics of a disc player.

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
- Refractive index is at 780 nm. The text does not name the wavelength; the index of the
  polycarbonate, 1.57, is the usual one for this wavelength and not printed.

## System

- Object at a distance of 0.75 from surface 1. It is the facet of the laser.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image: the last surface, plane. It is virtual and lies in front of the last lens surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.25 | 1.514 | cover glass of the laser |
| 2 | sphere | infinity | 1.0 | air |  |
| 3 | toroid | y: 50, x: -0.492126 | 2.7 | 1.57 | element 1, index assumed |
| 4 | toroid | y: -6.024096, x: -2.304147 | -5.53 | air |  |
| 5 | sphere | infinity |  |  | image, virtual |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| df | distance between the image in x and in y |  | 0 | mm | 0.3 | printed | text: one round beam with a numerical aperture of 0.15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.0 mm from the laser to the lens, including a cover glass of 0.25 mm, but not
  where the glass stands. It is put 0.75 mm from the laser here; its place changes nothing.
- Both directions seem to come from nearly one point: -5.42 mm (x) and -5.64 mm (y) in front of
  the last surface.
- Surface 3 in x and surface 4 in y are "slightly aspherical". The terms are not printed, so they
  are missing here.
- In the text the curvature of the exit surface in x is called R2,x, but its unit is that of a
  curvature.
- The table was read by an AI from the text of the patent and traced before it was taken.

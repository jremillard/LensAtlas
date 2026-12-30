# Beam shaper for a diode laser, into an optical fiber, two layers on a glass plate

- lens: US6075650A/fiber-coupler-1900
- source: US6075650A
- example: Diode-fiber coupler lens 1900, FIG. 19, in text.md
- type: beam shaper
- elements: 3
- surfaces: biconic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 1.55
- reading: AI

## Description

A lens less than a tenth of a millimeter from the end of a diode laser, by Rochester Photonics.
The light of such a laser leaves wide in one direction (y) and narrow in the other (x). The first
surface, with a tiny radius, slows the wide direction, so that behind a few millimeters of glass
both are equally broad. The second surface then makes the round beam converge onto the end of an
optical fiber. Both curved faces are thin layers on a flat glass plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Biconic: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)). The radius cell
  gives Ry (tangential in the patent) and Rx (sagittal).
- Refractive index is at 1550 nm.

## System

- Object at a distance of 0.075 from surface 1. It is the end face of the laser.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/1.5 for drawings.
- Field: not given in the text.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | biconic | y: 0.0553, x: infinity | 0.021 | 1.608 | polymer layer |
| 2 | sphere | infinity | 1.094 | 1.5 | glass plate |
| 3 | sphere | infinity | 0.02 | 1.608 | polymer layer |
| 4 | biconic | y: -0.2348, x: -0.2035 | 0.572 | air |  |
| 5 | sphere | infinity |  |  | image |

| term | surface 1 | surface 4 |
|---|---|---|
| Kx | 0 | -1.5198 |
| Ky | -2.6985 | -3.0582 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| by | paraxial image from the last surface, in y |  | 0.572 | mm | 0.01 | printed | table, last thickness |
| bx | paraxial image from the last surface, in x |  | 0.572 | mm | 0.015 | printed | table, last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the clear aperture at the last lens surface; its diameter is 1.3 times that of the
  beam (where the brightness falls to 1/e²).
- Check with rays near the axis: the light comes together 0.573 mm (y) and 0.561 mm (x) behind the
  lens; printed 0.572. A ray with a sine of 0.35 in y arrives at 6.5 degrees, one with 0.1 in x at
  7.9 degrees.
- The patent also adds a thin correction with Zernike terms to the last surface. Their values are
  not printed, so they are missing here.
- The table was read by an AI from the text of the patent and traced before it was taken.

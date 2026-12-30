# Beam shaper for a diode laser, round parallel beam, two layers on a glass plate

- lens: US6075650A/astigmatic-diode
- source: US6075650A
- example: Fourth lens, FIGS. 15 and 16, in text.md
- type: beam shaper
- elements: 3
- surfaces: biconic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.657
- reading: AI

## Description

A lens less than a tenth of a millimeter from the end of a diode laser, by Rochester Photonics.
The light of such a laser leaves wide in one direction (y) and narrow in the other (x). The first
surface, with a tiny radius, slows the wide direction, so that behind a few millimeters of glass
both are equally broad. The second surface then makes the round beam parallel. Both curved faces
are thin layers on a flat glass plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Biconic: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)). The radius cell
  gives Ry (tangential in the patent) and Rx (sagittal). The patent prints K for y only; Kx is
  taken as 0.
- Refractive index is at 657 nm.

## System

- Object at a distance of 0.131 from surface 1. It is the end face of the laser.
- Stop: surface 4.
- Aperture: 0.61 mm diameter at the stop.
- Field: not given in the text.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | biconic | y: 0.094, x: 0.204 | 0.0159 | 1.555 | polymer layer |
| 2 | sphere | infinity | 4.5 | 1.514 | glass plate |
| 3 | sphere | infinity | 0.0349 | 1.555 | polymer layer |
| 4 | biconic | y: -1.991, x: -1.793 | 10 | air |  |
| 5 | sphere | infinity |  |  | image |

| term | surface 1 | surface 4 |
|---|---|---|
| Kx | 0 | 0 |
| Ky | -3.1651 | -3.708 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| py | convergence of the light behind the lens in y, 1 / (distance from the last surface to the paraxial image) |  | 0 | 1/mm | 0.004 | printed | text: circular and collimated |
| px | convergence of the light behind the lens in x, 1 / (distance from the last surface to the paraxial image) |  | 0 | 1/mm | 0.004 | printed | text: circular and collimated |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full diameter of the light behind the lens is printed as 0.61 mm (0.50 mm where the brightness
  falls to 1/e²). The text puts the clear aperture at the last lens surface.
- Check with real rays: rays up to a numerical aperture of 0.2 leave parallel within 0.014 degrees
  in y and 0.084 degrees in x. At the last surface a ray with a sine of 0.2 stands 0.16 mm from
  the axis in y and 0.39 mm in x: that is how the oval beam becomes round.
- The last distance, 10 mm, is not from the patent. The light is parallel there.
- The laser is astigmatic: in x the light starts 0.005 mm deeper in the laser than in y. The
  checks here count with that; the object distance of the table is the one for y.
- The patent also adds a thin correction with Zernike terms to the last surface. Their values are
  not printed, so they are missing here.
- The table was read by an AI from the text of the patent and traced before it was taken.

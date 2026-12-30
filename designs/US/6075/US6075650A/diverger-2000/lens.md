# Beam shaper for a diode laser, round wide beam, two layers on a glass plate

- lens: US6075650A/diverger-2000
- source: US6075650A
- example: Circularizer/diverger lens 2000, FIG. 20, in text.md
- type: beam shaper
- elements: 3
- surfaces: biconic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.66
- reading: AI

## Description

A lens less than a tenth of a millimeter from the end of a diode laser, by Rochester Photonics.
The light of such a laser leaves wide in one direction (y) and narrow in the other (x). The first
surface, with a tiny radius, slows the wide direction, so that behind a few millimeters of glass
both are equally broad. The second surface then makes the round beam spread as if it came from one
point. Both curved faces are thin layers on a flat glass plate.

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
- Refractive index is at 660 nm.

## System

- Object at a distance of 0.075 from surface 1. It is the end face of the laser.
- Stop: surface 4.
- Aperture: 0.37 mm diameter at the stop.
- Field: not given in the text.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | biconic | y: 0.0988, x: infinity | 0.016 | 1.555 | polymer layer |
| 2 | sphere | infinity | 2.0 | 1.514 | glass plate |
| 3 | sphere | infinity | 0.002 | 1.555 | polymer layer |
| 4 | biconic | y: 1.224, x: 1.678 | -0.9 | air |  |
| 5 | sphere | infinity |  |  | image |

| term | surface 1 | surface 4 |
|---|---|---|
| Kx | 0 | -16.235 |
| Ky | -3.7266 | -6.76155 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| da | distance between the paraxial images in x and in y |  | 0 | mm | 0.05 | printed | text: free of astigmatism |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the clear aperture at the last lens surface. The ray at its edge leaves at 11.5
  degrees (printed). The diameter of 0.37 mm is calculated from that and the place of the virtual
  image.
- The light seems to come from 0.879 mm (y) and 0.963 mm (x) in front of the last surface. The
  patent says there is no astigmatism, so one of the printed numbers may be wrong by a little; it
  is not known which one.
- The printed thickness 0.002 of the last layer is thinner than the printed depth of its hollow
  face, 0.020 mm. It may be a misprint for 0.022 or 0.020. It is kept; it changes nothing that can
  be measured.
- The last distance, -0.9, is the calculated place of the virtual image, between those of x and y.
- The laser is astigmatic: in x the light starts 0.005 mm deeper in the laser than in y. The
  checks here count with that; the object distance of the table is the one for y.
- The patent also adds a thin correction with Zernike terms to the last surface. Their values are
  not printed, so they are missing here.
- The table was read by an AI from the text of the patent and traced before it was taken.

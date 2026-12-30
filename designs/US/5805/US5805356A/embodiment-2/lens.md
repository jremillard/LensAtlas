# Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1

- lens: US5805356A/embodiment-2
- source: US5805356A
- example: Second embodiment, Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, mirror
- materials: LaK8, F2, BK7, one index each
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.1
- wavelength_um: 0.4358
- reading: AI

## Description

A lens that copies a mask at its own size with the violet light of a mercury lamp, by Nikon. The
light goes through a prism and a few lenses to a concave mirror and comes back through the same
lenses, so most errors cancel. The prism splits the way in from the way out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 435.8 nm, the wavelength of the patent: LaK8 1.7294, F2 1.6443 and BK7 1.52667.

## System

- Object at a distance of 6 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1.
- Field: image heights up to 30.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 40 | LaK8 |  |
| 2 | sphere | infinity | 15.5 | BK7 |  |
| 3 | sphere | -54.27 | 32.65 | F2 |  |
| 4 | sphere | -77.46 | 2 | air |  |
| 5 | sphere | -78.69 | 34.23 | LaK8 |  |
| 6 | sphere | -124.94 | 323.54 | air |  |
| 7 | sphere | -452 | -323.54 | mirror | concave mirror, stop |
| 8 | sphere | -124.94 | -34.23 | LaK8 | surface 6 again |
| 9 | sphere | -78.69 | -2 | air | surface 5 again |
| 10 | sphere | -77.46 | -32.65 | F2 | surface 4 again |
| 11 | sphere | -54.27 | -15.5 | BK7 | surface 3 again |
| 12 | sphere | infinity | -40 | LaK8 | surface 2 again |
| 13 | sphere | infinity | -6 | air | surface 1 again |
| 14 | sphere | infinity |  |  | image |

LaK8 has the index 1.7294; F2 has the index 1.6443; BK7 has the index 1.52667. A mirror sends the
light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.1 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | -6 | mm | 0.35 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the concave mirror. The patent puts the lenses symmetrically around it, so it is the pupil.
- The table of the patent ends at the mirror. The way back is the same list in the other order.
- The prism is a flat plate here. The turn inside it is not in the table.
- The paraxial image is up to 0.3 mm from the printed distance. The light of the full aperture meets
  where the paraxial light does.
- Aperture: the numerical aperture 0.1 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives 2y = 60 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

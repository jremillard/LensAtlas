# Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1

- lens: US5805356A/embodiment-3
- source: US5805356A
- example: Third embodiment, Table 4, in text.md
- type: lithography, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: SK5, LaK8, F2, Silica, one index each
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
- The index at 435.8 nm, the wavelength of the patent: SK5 1.60101, LaK8 1.7294, F2 1.6443 and
  Silica 1.46674.

## System

- Object at a distance of 11.41 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.1.
- Field: image heights up to 36.5.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 49.39 | SK5 |  |
| 2 | sphere | infinity | 7.98 | Silica |  |
| 3 | sphere | infinity | 0.34 | air |  |
| 4 | sphere | infinity | 16.54 | Silica |  |
| 5 | sphere | -76.02 | 10.27 | LaK8 |  |
| 6 | sphere | -98.3 | 8.21 | air |  |
| 7 | sphere | -98.07 | 27.21 | F2 |  |
| 8 | sphere | -138.44 | 408.88 | air |  |
| 9 | sphere | -339.6 | 11.41 | LaK8 |  |
| 10 | sphere | -342.27 | 14.29 | air |  |
| 11 | sphere | -570.31 | -14.29 | mirror | concave mirror, stop |
| 12 | sphere | -342.27 | -11.41 | LaK8 | surface 10 again |
| 13 | sphere | -339.6 | -408.88 | air | surface 9 again |
| 14 | sphere | -138.44 | -27.21 | F2 | surface 8 again |
| 15 | sphere | -98.07 | -8.21 | air | surface 7 again |
| 16 | sphere | -98.3 | -10.27 | LaK8 | surface 6 again |
| 17 | sphere | -76.02 | -16.54 | Silica | surface 5 again |
| 18 | sphere | infinity | -0.34 | air | surface 4 again |
| 19 | sphere | infinity | -7.98 | Silica | surface 3 again |
| 20 | sphere | infinity | -49.39 | SK5 | surface 2 again |
| 21 | sphere | infinity | -11.41 | air | surface 1 again |
| 22 | sphere | infinity |  |  | image |

SK5 has the index 1.60101; LaK8 has the index 1.7294; F2 has the index 1.6443; Silica has the index
1.46674. A mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.1 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | -11.41 | mm | 0.35 | printed | last thickness of the table |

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
- Field: the patent gives 2y = 73 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

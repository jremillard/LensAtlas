# Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1

- lens: US5805356A/embodiment-1
- source: US5805356A
- example: First embodiment, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 6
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

- Object at a distance of 6.2 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.1.
- Field: image heights up to 31.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 41.3 | SK5 |  |
| 2 | sphere | infinity | 8 | Silica |  |
| 3 | sphere | infinity | 0.3 | air |  |
| 4 | sphere | infinity | 14 | Silica |  |
| 5 | sphere | -65.02 | 11.8 | LaK8 |  |
| 6 | sphere | -79.86 | 1.3 | air |  |
| 7 | sphere | -79.41 | 43.08 | F2 |  |
| 8 | sphere | -120.57 | 373.41 | air |  |
| 9 | sphere | -500 | -373.41 | mirror | concave mirror, stop |
| 10 | sphere | -120.57 | -43.08 | F2 | surface 8 again |
| 11 | sphere | -79.41 | -1.3 | air | surface 7 again |
| 12 | sphere | -79.86 | -11.8 | LaK8 | surface 6 again |
| 13 | sphere | -65.02 | -14 | Silica | surface 5 again |
| 14 | sphere | infinity | -0.3 | air | surface 4 again |
| 15 | sphere | infinity | -8 | Silica | surface 3 again |
| 16 | sphere | infinity | -41.3 | SK5 | surface 2 again |
| 17 | sphere | infinity | -6.2 | air | surface 1 again |
| 18 | sphere | infinity |  |  | image |

SK5 has the index 1.60101; LaK8 has the index 1.7294; F2 has the index 1.6443; Silica has the index
1.46674. A mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.1 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | -6.2 | mm | 0.35 | printed | last thickness of the table |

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
- Field: the patent gives 2y = 62 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

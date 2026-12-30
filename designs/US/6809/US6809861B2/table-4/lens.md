# End lens of the illumination of a stereo microscope, 90 mm

- lens: US6809861B2/table-4
- source: US6809861B2
- example: Table 4, in text.md
- type: microscope illuminator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- numerical_aperture: 0.111
- wavelength_um: 0.48
- reading: AI

## Description

The last part of the illumination of a fluorescence stereo microscope by Olympus Corporation, from
the patent "Optical apparatus". It brings the light from the side to the sample, so that the light
does not go through the objective. The focal length is 90 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 19.98.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | infinity | 0.3 | air | stop |
| 3 | 45.934 | 3.03 | 1.60711 / 39.21 | element 1 |
| 4 | 22.89 | 9.9669 | air |  |
| 5 | infinity | 15 | 1.52236 / 64.14 |  |
| 6 | infinity | 15 | 1.52236 / 64.14 |  |
| 7 | infinity | 10.1469 | air |  |
| 8 | 81.341 | 3.97 | 1.60711 / 39.21 | element 2 |
| 9 | 52.686 | 8.13 | 1.49267 / 70.23 | element 3 |
| 10 | -46.635 | 1 | air |  |
| 11 | infinity | 20 | 1.52236 / 64.14 |  |
| 12 | infinity | 25 | 1.52236 / 64.14 |  |
| 13 | infinity | 17.37 | 1.52236 / 64.14 |  |
| 14 | infinity | 93.830971 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints three numerical apertures at the sample for the three positions of the zoom. The
  largest was taken.
- The table changes the sign of radii and distances behind each mirror surface, 6, 12 and 13. Here
  the path is unfolded: the signs of surfaces 1 to 5 and of the distance 12 were turned.
- The sample is printed 65.18 mm behind the last surface. The paraxial focus for light from infinity
  lies 93.8 mm behind it, so the sample is not in the focus or a distance is misprinted. The focal
  length does not depend on that.
- Surfaces 11 to 14 are a wedge and a prism that bend the light toward the sample. The table prints
  no angles; here they are plates.
- The table was read by an AI from the text of the patent and traced before it was taken.

# End lens of the illumination of a stereo microscope, 75 mm

- lens: US6809861B2/table-3
- source: US6809861B2
- example: Table 3, in text.md
- type: microscope illuminator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75
- numerical_aperture: 0.133
- wavelength_um: 0.48
- reading: AI

## Description

The last part of the illumination of a fluorescence stereo microscope by Olympus Corporation, from
the patent "Optical apparatus". It brings the light from the side to the sample, so that the light
does not go through the objective. The focal length is 75 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 19.95.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 11 | 1.52236 / 64.14 |  |
| 3 | infinity | 11 | 1.52236 / 64.14 |  |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 5 | air | stop |
| 6 | -267.205 | 6.5 | 1.60711 / 39.21 | element 1 |
| 7 | 30.132 | 9.6 | air |  |
| 8 | -185.589 | 3.5 | 1.52236 / 64.14 | element 2 |
| 9 | -37.565 | 6.2 | air |  |
| 10 | -530.378 | 5.5 | 1.52236 / 64.14 | element 3 |
| 11 | -31.387 | 0 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 8 | air |  |
| 14 | infinity | 10 | 1.52236 / 64.14 |  |
| 15 | infinity | 10 | air |  |
| 16 | infinity | 15 | 1.52236 / 64.14 |  |
| 17 | infinity | 68.444596 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75 | mm | 0.3 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints three numerical apertures at the sample for the three positions of the zoom. The
  largest was taken.
- The sample is printed 50 mm behind the last surface. The paraxial focus for light from infinity
  lies 68.4 mm behind it, so the sample is not in the focus or a distance is misprinted. The focal
  length does not depend on that.
- The text gives 95 mm for the focal length, the table 75 mm. The lens has 75 mm.
- Surfaces 14 to 17 are two wedge prisms that bend the light toward the sample. The table prints no
  angles; here they are plates.
- The table was read by an AI from the text of the patent and traced before it was taken.

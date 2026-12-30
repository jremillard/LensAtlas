# End lens of the illumination of a stereo microscope, 95 mm

- lens: US6809861B2/table-2-2
- source: US6809861B2
- example: Table 2-2, in text.md
- type: microscope illuminator
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 95
- numerical_aperture: 0.106
- wavelength_um: 0.48
- reading: AI

## Description

The last part of the illumination of a fluorescence stereo microscope by Olympus Corporation, from
the patent "Optical apparatus". It brings the light from the side to the sample, so that the light
does not go through the objective. The focal length is 95 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 20.14.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 11 | 1.52236 / 64.14 |  |
| 3 | infinity | 11 | 1.52236 / 64.14 |  |
| 4 | infinity | 1 | air | stop |
| 5 | infinity | 5.5 | air |  |
| 6 | 143.595 | 24.19 | 1.52236 / 64.14 | element 1 |
| 7 | -502.795 | 1.1 | air |  |
| 8 | 62.528 | 25.19 | 1.59637 / 61.14 | element 2 |
| 9 | 142.471 | 68.702151 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95 | mm | 0.38 | printed | lens table of Table 2-2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints three numerical apertures at the sample for the three positions of the zoom. The
  largest was taken.
- The sample is printed 65 mm behind the last surface. The paraxial focus for light from infinity
  lies 68.7 mm behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Large objective of a stereo microscope, 51 mm

- lens: US8477417B2/table-1
- source: US8477417B2
- example: Table 1, FIG. 3, in text.md
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: AI

## Description

The common front objective of a parallel stereo microscope by Nikon Corporation, from the patent
"Imaging optical system, microscope apparatus including the imaging optical system, and stereoscopic
microscope apparatus". Two zoom systems stand side by side behind it, one for each eye, so it is
much wider than an ordinary objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: not given in the text.
- Image plane: the specimen, at the paraxial focus. The last thickness is calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.55 | 4.9 | 1.734 / 51.47 | patent surface 13 |
| 2 | 28.609 | 15.1 | 1.56907 / 71.31 | patent surface 12 |
| 3 | -188.057 | 9.05 | air | patent surface 11 |
| 4 | -33.123 | 4 | 1.5168 / 64.11 | patent surface 10 |
| 5 | -107.188 | 15.15 | 1.43426 / 94.85 | patent surface 9 |
| 6 | -38.548 | 0.8 | air | patent surface 8 |
| 7 | 49.681 | 15.4 | 1.49782 / 82.5 | patent surface 7 |
| 8 | -206.782 | 0.5 | air | patent surface 6 |
| 9 | 62.49 | 4 | 1.713 / 53.87 | patent surface 5 |
| 10 | 24.56 | 17.9 | 1.43426 / 94.85 | patent surface 4 |
| 11 | 1600.58 | 0.5 | air | patent surface 3 |
| 12 | 66.68 | 4.9 | 1.49782 / 82.5 | patent surface 2 |
| 13 | 249.743 | 25.66354 | air | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d_eyes | distance between the two optical axes behind the objective, highest power |  | 22 | mm | 0.088 | printed | text, paragraph 44 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length: 51.09 follows from the table. The variable systems of the
  patent are given as thin lenses only and are left out.
- The two light paths have a distance of 16 mm at the lowest and 22 mm at the highest power. They
  pass the objective beside its axis.
- A beam of NA 0.2 around the axis meets within a small part of a wavelength, so the table is right.
- Aperture: not printed. NA 0.2 is taken for the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.

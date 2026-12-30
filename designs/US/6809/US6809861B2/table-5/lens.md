# End lens of the illumination of a stereo microscope, 90 mm

- lens: US6809861B2/table-5
- source: US6809861B2
- example: Table 5, in text.md
- type: microscope illuminator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- numerical_aperture: 0.111
- half_field_deg: not given
- wavelength_um: 0.48
- reading: program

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | infinity | -10 | air | stop |
| 3 | 55.145 | 2.5 | 1.60711 / 39.21 | element 1 |
| 4 | 27.637 | 11 | air |  |
| 5 | infinity | 15 | 1.52236 / 64.14 |  |
| 6 | infinity | 15 | 1.52236 / 64.14 |  |
| 7 | infinity | 5 | air |  |
| 8 | infinity | 8.5 | 1.49267 / 70.23 | element 2 |
| 9 | -41.831 | 8 | air |  |
| 10 | infinity | 16 | 1.52236 / 64.14 |  |
| 11 | infinity | 16 | 1.52236 / 64.14 |  |
| 12 | infinity | 6.5 | air |  |
| 13 | 119.5 | 8.5 | 1.49267 / 70.23 | element 3 |
| 14 | infinity | 3.5 | air |  |
| 15 | infinity | 16 | 1.52236 / 64.14 |  |
| 16 | infinity | 16 | 1.52236 / 64.14 |  |
| 17 | infinity | 78 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 78 | mm | 0.312 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints three numerical apertures at the sample, 0.022, 0.06 and 0.111, for the three
  positions of the zoom in front. The largest was taken.

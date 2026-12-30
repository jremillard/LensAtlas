# Microscope objective for the lowest powers, 1x, NA 0.04, with an auxiliary lens behind the revolver

- lens: US6366398B1/table-8
- source: US6366398B1
- example: Table 8
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.04
- wavelength_um: 0.5876
- reading: AI

## Description

A very weak microscope objective by Nikon, made of two parts. The front part screws into the
revolver like every other objective. The last cemented doublet is a separate lens that is swung into
the light path behind the revolver, because such a weak objective is too long for the usual place.
The light leaves parallel; a tube lens with a focal length of 200 mm makes the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 34.1 from surface 1.
- Stop: -43.52 behind surface 9, calculated.
- Numerical aperture at the object 0.04.
- Field: object heights up to 12.5.
- Image plane: none, the light leaves nearly parallel to a tube lens.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.063 | 10 | 1.620409 / 60.14 |  |
| 2 | -23.25 | 2 | 1.749501 / 35.19 |  |
| 3 | -67.373 | 16.5 | air |  |
| 4 | -824.161 | 2 | 1.526820 / 51.35 |  |
| 5 | 12.198 | 4 | 1.784721 / 25.8 |  |
| 6 | 15.881 | 101.4 | air |  |
| 7 | -212.087 | 4 | 1.622801 / 57.03 |  |
| 8 | -29.568 | 2 | 1.749501 / 35.19 |  |
| 9 | -52.013 | -402865.9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200.1 | mm | 0.8 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length from the object to the last surface, 176 mm, is the sum of the printed
  distances.
- The magnification of the objective is the one with a tube lens of 200 mm, f(tube) / f.
- The patent says that the entrance pupil is at infinity, so the middle rays start parallel to the
  axis. They cross the axis where the stop is given here.
- Surfaces 7 to 9 are the auxiliary lens, which is the same for the 0.5x and the 1x objective of a
  pair.
- The table was read by an AI from the text of the patent and traced before it was taken.

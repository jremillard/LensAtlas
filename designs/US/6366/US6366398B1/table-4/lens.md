# Microscope objective for the lowest powers, 1x, NA 0.05, with an auxiliary lens behind the revolver

- lens: US6366398B1/table-4
- source: US6366398B1
- example: Table 4
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.05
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

- Object at a distance of 23.2 from surface 1.
- Stop: -2.99 behind surface 10, calculated.
- Numerical aperture at the object 0.05.
- Field: object heights up to 12.5.
- Image plane: none, the light leaves nearly parallel to a tube lens.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.514 | 17 | 1.796681 / 45.37 |  |
| 2 | -55.691 | 0.2 | air |  |
| 3 | 28.108 | 16 | 1.60311 / 60.65 |  |
| 4 | -42.967 | 2.5 | 1.671629 / 38.8 |  |
| 5 | -213.923 | 6.3 | air |  |
| 6 | -54.121 | 2.4 | 1.651599 / 58.5 |  |
| 7 | 21.196 | 110.4 | air |  |
| 8 | -280.994 | 4 | 1.617200 / 54.01 |  |
| 9 | -32.369 | 2 | 1.756920 / 31.62 |  |
| 10 | -56.067 | 1212397 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 204.3 | mm | 0.817 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length from the object to the last surface, 184 mm, is the sum of the printed
  distances.
- The magnification of the objective is the one with a tube lens of 200 mm, f(tube) / f.
- The patent says that the entrance pupil is at infinity, so the middle rays start parallel to the
  axis. They cross the axis where the stop is given here.
- Surfaces 8 to 10 are the auxiliary lens, which is the same for the 0.5x and the 1x objective of a
  pair.
- The table was read by an AI from the text of the patent and traced before it was taken.

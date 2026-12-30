# Microscope objective for the lowest powers, 0.5x, NA 0.025, with an auxiliary lens behind the revolver

- lens: US6366398B1/table-1
- source: US6366398B1
- example: Table 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.5
- numerical_aperture: 0.025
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

- Object at a distance of 7.8 from surface 1.
- Stop: 45.40 behind surface 11, calculated.
- Numerical aperture at the object 0.025.
- Field: object heights up to 25.
- Image plane: none, the light leaves nearly parallel to a tube lens.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.754 | 8 | 1.74400 / 45.0 |  |
| 2 | 239.108 | 0.2 | air |  |
| 3 | 56.522 | 8.5 | 1.65844 / 50.84 |  |
| 4 | -230.48 | 3 | 1.68893 / 31.08 |  |
| 5 | 81.358 | 24 | air |  |
| 6 | -59.222 | 2 | 1.651599 / 58.5 |  |
| 7 | 13.936 | 4.6 | 1.804581 / 25.5 |  |
| 8 | 18.297 | 119.9 | air |  |
| 9 | -230.781 | 4 | 1.622801 / 57.03 |  |
| 10 | -31.106 | 2 | 1.749501 / 35.19 |  |
| 11 | -54.724 | -341904.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 399.5 | mm | 1.6 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length from the object to the last surface, 184 mm, is the sum of the printed
  distances.
- The magnification of the objective is the one with a tube lens of 200 mm, f(tube) / f.
- The patent says that the entrance pupil is at infinity, so the middle rays start parallel to the
  axis. They cross the axis where the stop is given here.
- Surfaces 9 to 11 are the auxiliary lens, which is the same for the 0.5x and the 1x objective of a
  pair.
- The table was read by an AI from the text of the patent and traced before it was taken.

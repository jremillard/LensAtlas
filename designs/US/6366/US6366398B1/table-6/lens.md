# Microscope objective for the lowest powers, 1x, NA 0.05, with an auxiliary lens behind the revolver

- lens: US6366398B1/table-6
- source: US6366398B1
- example: Table 6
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

- Object at a distance of 17.2 from surface 1.
- Stop: 1.81 behind surface 10, calculated.
- Numerical aperture at the object 0.05.
- Field: object heights up to 12.5.
- Image plane: none, the light leaves nearly parallel to a tube lens.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | 1.748099 / 52.3 |  |
| 2 | -142.75 | 0.5 | air |  |
| 3 | 39.434 | 10 | 1.787971 / 47.47 |  |
| 4 | -31.5 | 9 | 1.625882 / 35.7 |  |
| 5 | 119.327 | 2.9 | air |  |
| 6 | -48.611 | 2.4 | 1.516800 / 64.1 |  |
| 7 | 21 | 114 | air |  |
| 8 | -244.67 | 3.5 | 1.658440 / 50.84 |  |
| 9 | -31.533 | 2 | 1.756920 / 31.62 |  |
| 10 | -59.519 | 460139.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 202.7 | mm | 0.811 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length from the object to the last surface, 181.5 mm, is the sum of the printed
  distances.
- The magnification of the objective is the one with a tube lens of 200 mm, f(tube) / f.
- The patent says that the entrance pupil is at infinity, so the middle rays start parallel to the
  axis. They cross the axis where the stop is given here.
- Surfaces 8 to 10 are the auxiliary lens, which is the same for the 0.5x and the 1x objective of a
  pair.
- The table was read by an AI from the text of the patent and traced before it was taken.

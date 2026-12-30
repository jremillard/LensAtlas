# Endoscope lens that squeezes the picture, F/4.2 and F/6.1

- lens: US5598205A/embodiment-1
- source: US5598205A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.404
- f_number: 6.1
- half_field_deg: 27.6
- magnification: -0.12852
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for video endoscopes by Olympus. Two cylinder surfaces make the picture smaller in one
direction than in the other, so that a wide picture fits on a square image sensor. The electronics
stretch it again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Where a surface has two radii, y: is the one in the drawing plane (y-z) and x: the one across it
  (x-z).

## System

- Object at a distance of 10.8696 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.0105.
- Field: image heights up to 0.728.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cylinder | y: 3.408316, x: infinity | 0.3304 | 1.88300 / 40.78 | cylinder, see notes |
| 2 | sphere | 0.6783 | 0.6 | air |  |
| 3 | sphere | 3.5348 | 1.3652 | 1.72916 / 54.68 |  |
| 4 | sphere | -1.36 | 0.087 | air |  |
| 5 | sphere | infinity | 0.3478 | 1.52287 / 59.89 | stop |
| 6 | sphere | infinity | 0.0261 | air |  |
| 7 | sphere | infinity | 0.5391 | 1.52000 / 74.00 |  |
| 8 | sphere | infinity | 0.1391 | air |  |
| 9 | sphere | 2.9104 | 1.2609 | 1.69680 / 55.52 |  |
| 10 | sphere | -0.9191 | 0.2609 | 1.84666 / 23.78 |  |
| 11 | sphere | -3.8252 | 0.087 | air |  |
| 12 | sphere | infinity | 0.3478 | 1.52287 / 59.89 |  |
| 13 | cylinder | y: 2, x: infinity | 0.5739 | air | cylinder, see notes |
| 14 | sphere | infinity | 0.8696 | 1.51633 / 64.15 |  |
| 15 | sphere | infinity | -0.0003135252 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the y direction |  | 1.404 | mm | 0.006 | printed | table, f_y |
| magnification | magnification in the y direction |  | -0.12852 |  | 0.0006 | printed | table |
| f_x | focal length in the x direction (z in the patent) |  | 1 | mm | 0.004 | printed | table, f_z |
| magnification_x | magnification in the x direction (z in the patent) |  | -0.08859 |  | 0.0004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the two directions y and z; z is x here. Focal length, F-number and half field in
  the header are those of y. Along x they are 1.000, F/4.218 and 43.874 degrees.
- The two special surfaces are printed as "aspherical" with the only term B y², 0.14670 for surface
  1 and 0.25000 for surface 13. That is a parabola with the radius 1 / (2 B) at the vertex, written
  here as a cylinder. The printed powers 0.25907 and -0.2614 fit.
- The terms y⁴ and higher are printed as 0. A parabola is a cylinder with the conic constant -1; the
  difference to the round one written here counts only far from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.

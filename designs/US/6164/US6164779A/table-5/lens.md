# Contact gonioscopy lens with two ring mirrors, table 5

- lens: US6164779A/table-5
- source: US6164779A
- example: Table 5, FIG. 5 in text.md
- type: gonioscopy lens
- elements: 4
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that a doctor sets on the eye to look into the angle between iris and cornea, where the
liquid of the eye drains and where glaucoma begins. Light from there cannot leave the eye without a
contact lens because it is totally reflected. The rims of the plastic body are mirrors; the middle
is clear. The light goes back and forth between them. The picture is real, upright and stands in
front of the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say to which wavelength the index belongs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.7 from surface 1, in a medium 1.336.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -8 | 9 | 1.49 | surface 2 of the patent |
| 2 | conic | -20.5 | -11 | mirror | surface 3 of the patent, outer zone, reflecting |
| 3 | conic | 20.5 | 11 | mirror | surface 1 of the patent, outer zone, reflecting |
| 4 | conic | -20.5 | 9 | 1.883 | surface 3 of the patent |
| 5 | sphere | -6.5 | 0.5 | air | surface 4 of the patent |
| 6 | conic | 26.90302 | 7.3 | 1.883 | surface 5 of the patent |
| 7 | conic | -9.782915 | 11.5 | air | surface 6 of the patent |
| 8 | sphere | infinity |  |  | image |

Materials are the refractive index as the patent prints it: PMMA 1.49, LAH-58 1.883, LAL-59 1.734,
LAH-55 1.835.

| surface | K |
|---|---|
| 2 | -1 |
| 3 | -1 |
| 4 | -1 |
| 6 | -6.371623 |
| 7 | -3.185811 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| orientation | 1 if the image is upright, -1 if it is inverted | object point 6 mm from the axis, narrow beam as in the notes | 1 |  | 0.01 | printed | description of the embodiments, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: a narrow beam from the edge of the iris (6 mm from the axis, 3.7 mm
  behind the cornea; these two numbers are not from the patent) at 55° to the axis is sharp within
  0.0055 mm at a distance of 8.8 mm from the last surface. The patent says 11.5 mm.
- This difference of about 3 mm is not explained. The patent does not say for which point of the eye
  its number holds.
- The patent gives places measured from the front of the eye; the thicknesses are their differences.
  The table shows the surfaces in the order in which the light meets them.
- The table was read by an AI from the text of the patent and traced before it was taken.

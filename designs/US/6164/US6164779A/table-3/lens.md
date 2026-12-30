# Contact gonioscopy lens with two ring mirrors, table 3

- lens: US6164779A/table-3
- source: US6164779A
- example: Table 3, FIG. 3 in text.md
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
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -8 | 9 | 1.49 | surface 2 of the patent |
| 2 | conic | -20.5 | -10.5 | mirror | surface 3 of the patent, outer zone, reflecting |
| 3 | conic | 25 | 22.55 | mirror | surface 1 of the patent, outer zone, reflecting |
| 4 | conic | -6.5 | 0.5 | air | surface 4 of the patent |
| 5 | conic | 31.06588 | 7 | 1.883 | surface 5 of the patent |
| 6 | conic | -11.29668 | 13.7 | air | surface 6 of the patent |
| 7 | sphere | infinity |  |  | image |

Materials are the refractive index as the patent prints it: PMMA 1.49, LAH-58 1.883, LAL-59 1.734,
LAH-55 1.835.

| surface | K |
|---|---|
| 2 | -0.1047366 |
| 3 | -5.599295 |
| 4 | -0.08637812 |
| 5 | -4.567719 |
| 6 | -2.283859 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance along the axis from the last surface to the sharpest point of the beam | object point 6 mm from the axis and 3.7 mm in front of surface 1, in a medium of index 1.336; narrow beam at 60 degrees to the axis, toward the axis | 13.7 | mm | 1.2 | printed | text before the table, text.md |
| orientation | 1 if the image is upright, -1 if it is inverted | object point 6 mm from the axis, narrow beam as in the notes | 1 |  | 0.01 | printed | description of the embodiments, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the second mirror the light passes the middle of surface 3, where a cap of the same plastic
  is glued on. That face does nothing and is not listed.
- How the table was proven: a narrow beam from the edge of the iris (6 mm from the axis, 3.7 mm
  behind the cornea; these two numbers are not from the patent) at 60° to the axis is sharp within
  0.018 mm at a distance of 14.0 mm from the last surface.
- The patent gives places measured from the front of the eye; the thicknesses are their differences.
  The table shows the surfaces in the order in which the light meets them.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Contact ophthalmoscopy lens with a small convex mirror, table 16

- lens: US6164779A/table-16
- source: US6164779A
- example: Table 16, FIG. 18 in text.md
- type: ophthalmoscopy lens
- elements: 3
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that a doctor sets on the eye to see a wide field of the retina. The rims of the plastic body
are mirrors; the middle is clear. The light goes back and forth between them. The picture lies
inside the lens and is inverted.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent does not say to which wavelength the index belongs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -7.55 | 17 | 1.49 | surface 2 of the patent |
| 2 | conic | -15.27 | -10.25 | mirror | surface 3 of the patent, outer zone, reflecting |
| 3 | conic | -3.5 | 10.25 | mirror | surface 4 of the patent, outer zone, reflecting |
| 4 | conic | -15.27 | -10 | air | surface 3 of the patent |
| 5 | sphere | infinity |  |  | image |

Materials are the refractive index as the patent prints it: PMMA 1.49, LAH-58 1.883, LAL-59 1.734,
LAH-55 1.835.

| surface | K |
|---|---|
| 1 | -0.18 |
| 2 | -0.067204 |
| 3 | -0.6640848 |
| 4 | -0.067204 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| orientation | 1 if the image is upright, -1 if it is inverted | parallel light that rises at 40 degrees to the axis comes from a point of the retina below the axis; upright means that its image is below the axis too | -1 |  | 0.01 | printed | description of the embodiments, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: parallel light through a pupil of 1 mm diameter, 3 mm behind the cornea
  (this place is not from the patent), is sharp within 0.016 mm at all field angles from 0 to 60
  degrees.
- The patent gives places measured from the front of the eye; the thicknesses are their differences.
  The table shows the surfaces in the order in which the light meets them.
- The table was read by an AI from the text of the patent and traced before it was taken.

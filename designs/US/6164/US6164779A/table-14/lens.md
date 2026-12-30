# Contact ophthalmoscopy lens with four mirrors, table 14

- lens: US6164779A/table-14
- source: US6164779A
- example: Table 14, FIG. 16 in text.md
- type: ophthalmoscopy lens
- elements: 4
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that a doctor sets on the eye to see a wide field of the retina. The rims of the plastic body
are mirrors; the middle is clear. The light goes back and forth between them. The picture is real,
upright and stands in front of the lens.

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
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -7.55 | 3 | 1.49 | surface 2 of the patent |
| 2 | conic | -12.8333 | -5 | mirror | surface 3 of the patent, outer zone, reflecting |
| 3 | conic | 17.5 | 11.1 | mirror | surface 1 of the patent, outer zone, reflecting |
| 4 | sphere | infinity | -7 | mirror | surface 5 of the patent, outer zone, reflecting |
| 5 | conic | 21.5 | 7.5 | mirror | surface 4 of the patent, outer zone, reflecting |
| 6 | conic | -21.5 | 14.5 | air | surface 6 of the patent |
| 7 | sphere | infinity |  |  | image |

Materials are the refractive index as the patent prints it: PMMA 1.49, LAH-58 1.883, LAL-59 1.734,
LAH-55 1.835.

| surface | K |
|---|---|
| 1 | -0.18 |
| 2 | -1 |
| 3 | -1 |
| 5 | -1.16 |
| 6 | -1.16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| orientation | 1 if the image is upright, -1 if it is inverted | parallel light that rises at 40 degrees to the axis comes from a point of the retina below the axis; upright means that its image is below the axis too | 1 |  | 0.01 | printed | description of the embodiments, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two plastic bodies are glued together at surface 3. The light passes this glued face, which
  does nothing and is not listed.
- How the table was proven: parallel light through a pupil of 1 mm diameter, 3 mm behind the cornea
  (this place is not from the patent), is sharp within 0.051 mm at all field angles from 0 to 60
  degrees.
- The patent gives places measured from the front of the eye; the thicknesses are their differences.
  The table shows the surfaces in the order in which the light meets them.
- The table was read by an AI from the text of the patent and traced before it was taken.

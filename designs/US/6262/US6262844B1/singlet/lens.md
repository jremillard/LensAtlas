# Plain acrylic lens for comparison, f 204 mm, F/10

- lens: US6262844B1/singlet
- source: US6262844B1
- example: Table 2, Refractive Singlet, in text.md
- type: athermal lens
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 204.2
- f_number: 10.25
- wavelength_um: 0.6328
- reading: AI

## Description

A single acrylic lens, given for comparison. When it warms up from 20 to 70 degrees, its focus moves
by 3.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.6328 um. The patent names only acrylic. 1.4898 is the usual value for
  acrylic at this wavelength. It gives the printed focal length, and it fits the ring radii of Table
  3.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 20.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.25 | 1.4898 | element 1 |
| 2 | -100 | 204.2 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -2.2194 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 204.2 | mm | 0.2 | printed | Table 2 in text.md |
| bf | back focal distance |  | 204.2 | mm | 0.2 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Defocus when warm, printed: 1.6 mm at 45 degrees, 3.3 mm at 70 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

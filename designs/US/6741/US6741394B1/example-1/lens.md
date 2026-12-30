# One pair of small lenses of a fly-eye light mixer for 248 nm, f = 1.336 mm

- lens: US6741394B1/example-1
- source: US6741394B1
- example: the numerical example, text (91)
- type: lithography, lighting
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.248
- reading: AI

## Description

A machine for printing chips needs very even light. A fly-eye mixer does this with thousands of tiny
lenses side by side, each of which makes its own picture of the lamp. This is one pair of them. All
four faces are hyperbolas. By Nikon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 248 nm (fused silica).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, the rectangular rim of the first lens.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.76 | 1 | 1.50839 | first small lens, asphere |
| 2 | -1.76 | 0.4 | air | asphere |
| 3 | 1.76 | 1 | 1.50839 | second small lens, asphere |
| 4 | -1.292 | 0.18542 | air | asphere |

Materials are the index at 248 nm.

| surface | K |
|---|---|
| 1 | -2.5 |
| 2 | -2.5 |
| 3 | -2.5 |
| 4 | -2.5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.336 | mm | 0.00534 | printed | text (91) |
| bf | distance from the last surface to the focus |  | 0.18542 | mm | 0.01 | printed | text (91), last d |

## Printed but not compared

- Spherical aberration -0.0021, deviation from the sine condition 0.0051, coma -0.0004, text (94).

## Notes

- The lenses are rectangles, 0.486 mm × 0.18 mm. The last face is 0.275 mm × 0.18 mm. The aperture
  is thus a rectangle, which the lines above cannot say.
- The table was read by an AI from the text of the patent and traced before it was taken.

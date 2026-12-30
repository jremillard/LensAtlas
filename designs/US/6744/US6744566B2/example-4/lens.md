# Collimator lens for optical fibers, symmetric double asphere, 1.944 mm

- lens: US6744566B2/example-4
- source: US6744566B2
- example: Example 4, in text.md
- type: fiber collimator
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.944
- wavelength_um: 1.55
- reading: AI

## Description

A tiny lens with two equal conic surfaces, by Eastman Kodak, that makes the light from the end of an
optical fiber parallel. A second lens of the same kind sends it into the next fiber. As both sides
are the same, the lens cannot be put in the wrong way round, and the two gentle curves are easier to
press than one strong one. The table runs from the parallel light to the fiber.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 1550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.0.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.041816 | 2.5 | 1.7028 | element 1, asphere |
| 2 | -2.041816 | 0.963 | air | asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 1 | -1.946435 |
| 2 | -1.946435 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.944 | mm | 0.0078 | printed | Example 4, text.md |
| bf | paraxial image from the last surface |  | 0.963 | mm | 0.01 | printed | Example 4, text.md, back focal distance |
| w | wavefront error on the axis, rms |  | 0.0027 | waves | 0.002 | printed | Example 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives curvatures; the radii here are 1/curvature.
- The minus sign of the conic constant of surface 2 is lost in the text ("k-1.946435"); the lens is
  symmetric.
- The table was read by an AI from the text of the patent and traced before it was taken.

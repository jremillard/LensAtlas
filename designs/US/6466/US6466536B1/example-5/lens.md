# Optical disc lens or collimator, 2 elements, 0.49636 mm

- lens: US6466536B1/example-5
- source: US6466536B1
- example: Example 5 in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.49636
- numerical_aperture: 0.9
- wavelength_um: 0.41
- reading: AI

## Description

An objective for optical discs with a very high numerical aperture (0.9), in blue laser light. The
first lens is an asphere that is sharp by itself; the second is flat on the side of the disc and
almost touches it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser (410 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 0.893.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.48792 | 0.58 | 1.52749 | element 1, asphere |
| 2 | -2.61523 | 0.196 | air |  |
| 3 | 0.3 | 0.295 | 1.68981 | element 2 |
| 4 | infinity | 0.001283932 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9272512725 | 2.974350621E-01 | 1.890349216E-01 | 1.013725312E+00 | -1.029224534E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.49636 | mm | 0.00199 | printed | Example 5 in text.md |
| f1 | focal length | surfaces 1 to 2, the first lens | 0.83333 | mm | 0.0005 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K of the patent is K + 1 here. With it the first lens alone is free of spherical aberration, as
  printed (0.00 waves). With K taken as printed it is not.
- The light goes on into the medium, which lies 1 to 2 um behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.

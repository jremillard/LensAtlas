# Collimator lens for optical fibers at 1550 nm, NA 0.5, f 1.5 mm

- lens: US6744563B2/example-1
- source: US6744563B2
- example: Example 1 in text.md
- type: collimator lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- numerical_aperture: 0.5
- wavelength_um: 1.55
- reading: AI

## Description

A small plano-convex lens by Olympus with an aspheric face, for telecommunication. It turns the
light from the end of a fiber into a parallel beam.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 1550 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.5.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7292 | 0.93 | 1.48597 | nd 1.49700, Abbe number 81.6, asphere |
| 2 | infinity | 0.894 | air |  |
| 3 | infinity | -0.0193497 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.615 | 2.743E-02 | 1.707E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.006 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is read backwards: the parallel beam comes first, the end of the fiber is the image.
- The printed distance from fiber to lens (0.894 mm) is 0.02 mm longer than the paraxial one (0.875
  mm).
- Check: the wave error on the axis is 0.000 waves (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

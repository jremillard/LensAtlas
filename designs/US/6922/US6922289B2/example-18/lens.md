# Objective for blue-laser discs, one lens, 1.18 mm, NA 0.85

- lens: US6922289B2/example-18
- source: US6922289B2
- example: Example 18 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.177
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens by Minolta with two aspheric faces and a very large aperture for discs with a
thin cover layer (0.1 mm), light of 405 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.0009.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.943 | 1.466 | 1.79976 | objective, asphere |
| 2 | -200.298 | 0.304 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | -0.0016923 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.68485 | 3.20438E-01 | -1.00099E-01 | -1.60101E-01 | 5.77481E-01 | -7.42983E-01 | 4.49067E-01 | -1.08058E-01 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.177 | mm | 0.00471 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- Misprint corrected: A16 of surface 1 is -1.08058E-01; the patent text has -1.08058E-02. As printed
  the wave error is 10 waves, with E-01 0.008.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.008 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

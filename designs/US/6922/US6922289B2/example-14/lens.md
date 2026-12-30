# Objective for blue-laser discs, one lens, 1.87 mm, NA 0.8

- lens: US6922289B2/example-14
- source: US6922289B2
- example: Example 14 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.874
- numerical_aperture: 0.8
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
- Entrance pupil diameter 2.9984.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.662 | 2.52 | 1.79976 | objective, asphere |
| 2 | -4.983 | 0.55 | air | asphere |
| 3 | infinity | 0.1 | 1.6204 | cover layer of the disc |
| 4 | infinity | -0.0003024 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.93917 | 1.20736E-02 | 2.26426E-03 | -3.71101E-03 | 3.95061E-03 | -2.65101E-03 | 8.56739E-04 | -1.28429E-04 |
| 2 | 0 | 1.64394E-01 | -3.86037E-01 | 3.70083E-01 | -2.83734E-02 | -2.90003E-01 | 2.55789E-01 | -7.11354E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.874 | mm | 0.0075 | printed | condition (3), r1/f, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length follows from the printed values of the conditions (r1/f and d/f).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.010 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

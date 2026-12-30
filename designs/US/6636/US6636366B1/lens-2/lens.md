# Single-lens blue-laser disc objective, NA 0.8, f 1.75 mm

- lens: US6636366B1/lens-2
- source: US6636366B1
- example: Tables 5 to 8 (repeated in 19 to 22) in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.75
- numerical_aperture: 0.8
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens with two aspheric faces by Victor Company of Japan (JVC), for discs with a cover
layer of 0.1 mm. The rule of the patent chooses the front radius so that shifted or tilted faces do
little harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.8.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45 | 2.5 | 1.75 | objective, asphere |
| 2 | -3.613636 | 0.395 | air | asphere |
| 3 | infinity | 0.1 | 1.62230752 | cover layer of the disc |
| 4 | infinity | 0.000256 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.9753354 | 2.3305393E-02 | 1.7039056E-03 | 2.3431785E-03 | -2.3798936E-03 | 1.3373117E-03 | -3.5090993E-04 |
| 2 | -188.2991 | 1.7601287E-01 | -5.4949768E-01 | 5.0420582E-01 | 1.2942116E-01 | -3.7309714E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75 | mm | 0.007 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has the conic constant -188.2991 one line too low, at the disc. It belongs to surface 2.
- Misprint corrected: A6 of surface 1 is 0.0017039056; the patent text has 0.017039056 (tables 7 and
  21). As printed the wave error is 57 waves, corrected 0.001.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

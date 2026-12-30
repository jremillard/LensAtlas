# Single-lens blue-laser disc objective, NA 0.85, f 2 mm

- lens: US6636366B1/lens-1
- source: US6636366B1
- example: Tables 1 to 4 (repeated in 15 to 18) in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.85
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
- Entrance pupil diameter 3.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.71 | 2.75 | 1.85 | objective, asphere |
| 2 | -75.9027 | 0.4605 | air | asphere |
| 3 | infinity | 0.1 | 1.62230752 | cover layer of the disc |
| 4 | infinity | 6.58e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.9168291 | 1.3687371E-02 | 8.7533585E-04 | 1.117603E-03 | -7.7467164E-04 | 3.0433925E-04 | -5.3502493E-05 |
| 2 | 2518.06 | 2.2363727E-01 | -5.8889528E-01 | 7.2567392E-01 | -4.7382503E-01 | 1.2985027E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the patent prints the same number (0.00087533585) for A6 and A8 of surface 1,
  in the tables 3 and 17. As printed the wave error is 3.2 waves. If A8 alone is left free, the lens
  becomes perfect (0.002 waves) at 0.0011176; no other single number does that. So A8 here is worked
  out by tracing and not printed.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.002 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

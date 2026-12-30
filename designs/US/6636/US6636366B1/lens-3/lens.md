# Single-lens blue-laser disc objective, NA 0.85, f 2.2 mm

- lens: US6636366B1/lens-3
- source: US6636366B1
- example: Tables 9 to 13 (repeated in 23 to 27) in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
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
- Entrance pupil diameter 3.74.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.812171 | 3.104 | 1.7677559 | objective, asphere |
| 2 | -6.507584 | 0.500289 | air | asphere |
| 3 | infinity | 0.1 | 1.62031432 | cover layer of the disc |
| 4 | infinity | 0.0022086 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.3371789 | -9.2006967E-04 | -2.5706693E-04 | -5.7872391E-04 | 2.222827E-04 | -5.6787923E-05 |
| 2 | -845.6516 | 6.1448774E-02 | -1.3995629E-01 | 1.2867014E-01 | -4.3733069E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.0088 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass is NBF1.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.037 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Disc lens for two disc thicknesses, f 3.36 mm, NA 0.58

- lens: US5724335A/example-5
- source: US5724335A
- example: Example 5
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.635
- reading: AI

## Description

A single aspheric lens that reads two kinds of discs, by Konica: the DVD with a cover of 0.6 mm and
the CD with one of 1.2 mm. For the CD the laser is moved closer, so that the light spreads when it
meets the lens. The lens breaks the sine rule a little on purpose, so that both discs stand a small
tilt.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter 3.898.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | D3 | D4 |
|---|---|---|---|
| 1 | infinity | 1.567 | 0.6 |
| 2 | 62.637 | 1.376 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.13 | 2.6 | 1.49810 | element 1, asphere |
| 2 | -4.644 | 0.05 | air | asphere |
| 3 | infinity | D3 | air | stop |
| 4 | infinity | D4 | 1.58 | disc |
| 5 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.5975 | 5.2539E-03 | -1.9548E-03 | 5.7659E-04 | -6.3282E-05 |
| 2 | -63.575 | -1.3166E-02 | 1.0593E-02 | -3.4601E-03 | 3.9428E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3607544 | mm | 0.0100822632 | printed | example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two positions: a thin disc of 0.6 mm with parallel light, and a thick disc of 1.2 mm with light
  that spreads from a point. The object distance is calculated from the printed magnification of
  -0.0561.
- Two terms are misprinted, both for r¹⁰: the table prints -6.32820E-6 for the first surface and
  -3.94280E-4 for the second. With -6.3282E-5 and +3.9428E-4 the light of both positions comes
  together within about 0.003 mm for the whole opening; as printed the outer rays do not get through
  the lens. Both changes were found together by tracing.
- Check with real rays: at the back of the disc they miss the axis by at most 1.0 µm at NA 0.58
  (thin disc) and 3.1 µm at NA 0.55 (thick disc), before refocusing.
- The stop of 2.71 mm diameter lies 0.05 mm behind the lens. Its opening is the same for both discs.
- The wavelength is not printed with the examples; the text names 635 nm for such a lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

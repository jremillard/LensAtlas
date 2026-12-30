# Disc lens for two disc thicknesses, f 3.36 mm, NA 0.6

- lens: US5724335A/example-3
- source: US5724335A
- example: Example 3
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
- Stop: surface 1.
- Entrance pupil diameter 4.034.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | D2 | D3 |
|---|---|---|---|
| 1 | infinity | 1.53 | 0.6 |
| 2 | 59.037 | 1.351 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.08 | 2.7 | 1.49810 | element 1, asphere |
| 2 | -4.875 | D2 | air | asphere |
| 3 | infinity | D3 | 1.58 | disc |
| 4 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.89452 | 6.3906E-03 | 3.1609E-04 | 1.7649E-05 | -1.5894E-05 |
| 2 | -20.325 | 1.989E-02 | -1.1189E-02 | 2.6971E-03 | -2.6492E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.360755 | mm | 0.010082265 | printed | example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two positions: a thin disc of 0.6 mm with parallel light, and a thick disc of 1.2 mm with light
  that spreads from a point. The object distance is calculated from the printed magnification of
  -0.0597.
- The table prints A2 of the first surface (r⁶) as -3.16090E-4. The sign must be positive: then the
  light of both positions meets within 0.002 mm at the edge of the lens, as printed it misses by
  0.16 mm.
- Check with real rays: at the back of the disc they miss the axis by at most 0.4 µm at NA 0.6 (thin
  disc) and 1.3 µm at NA 0.38 (thick disc), before refocusing.
- The wavelength is not printed with the examples; the text names 635 nm for such a lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

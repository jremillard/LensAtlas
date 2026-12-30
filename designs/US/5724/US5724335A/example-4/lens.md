# Disc lens for two disc thicknesses, f 3.36 mm, NA 0.6

- lens: US5724335A/example-4
- source: US5724335A
- example: Example 4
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
- Entrance pupil diameter 4.116.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | D2 | D3 |
|---|---|---|---|
| 1 | infinity | 1.57 | 0.6 |
| 2 | 47.976 | 1.44 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.138 | 2.7 | 1.49810 | element 1, asphere |
| 2 | -4.473 | D2 | air | asphere |
| 3 | infinity | D3 | 1.58 | disc |
| 4 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.48873 | -5.0964E-04 | -2.7161E-04 | -9.274E-06 | -2.539E-06 |
| 2 | -22.456 | 7.7304E-04 | 4.1238E-04 | -8.5453E-05 | 8.7183E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.360755 | mm | 0.010082265 | printed | example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two positions: a thin disc of 0.6 mm with parallel light, and a thick disc of 1.2 mm with light
  that spreads from a point. The object distance is calculated from the printed magnification of
  -0.0742.
- Check with real rays: at the back of the disc they miss the axis by at most 0.3 µm at NA 0.6 (thin
  disc) and 0.2 µm at NA 0.38 (thick disc), before refocusing.
- The wavelength is not printed with the examples; the text names 635 nm for such a lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

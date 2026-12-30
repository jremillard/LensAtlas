# Disc lens for two disc thicknesses, f 3.07 mm, NA 0.6

- lens: US5724335A/example-2
- source: US5724335A
- example: Example 2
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
- Entrance pupil diameter 3.7.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | D2 | D3 |
|---|---|---|---|
| 1 | infinity | 1.313 | 0.6 |
| 2 | 53.04 | 1.12 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.929 | 2.6 | 1.49810 | element 1, asphere |
| 2 | -4.058 | D2 | air | asphere |
| 3 | infinity | D3 | 1.58 | disc |
| 4 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.55898 | 1.1893E-03 | -1.9312E-04 | 4.0497E-06 | -2.6998E-05 |
| 2 | -24.19 | 6.6137E-03 | -4.2513E-03 | 7.2642E-04 | -3.9904E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0679968 | mm | 0.0092039904 | printed | example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two positions: a thin disc of 0.6 mm with parallel light, and a thick disc of 1.2 mm with light
  that spreads from a point. The object distance is calculated from the printed magnification of
  -0.0606.
- Check with real rays: at the back of the disc they miss the axis by at most 1.8 µm at NA 0.6 (thin
  disc) and 0.7 µm at NA 0.38 (thick disc), before refocusing.
- The wavelength is not printed with the examples; the text names 635 nm for such a lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

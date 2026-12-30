# Infrared lens around a camera lens for visible light, 48.7 mm

- lens: US6870690B1/table-1a
- source: US6870690B1
- example: Tables 1A and 1B, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, conic, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 48.7
- wavelength_um: 10.0
- reading: AI

## Description

The infrared half of a lens for two kinds of light. A small lens for visible light sits in a hole in
the middle of these large infrared lenses. So the heat picture and the normal picture are taken from
the same place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive terms C2, C4, C6 are the light path in mm that the grooves add: C2 y² + C4 y⁴ + C6
  y⁶, with y in mm. A negative C2 focuses. The refraction-only focal length of this table is
  therefore different.
- Printed as phase in radians at a radius of 28 mm: -71.430552, -194.74879, 744.14389, -685.68238.
  Changed to mm of path at 10 µm.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter 50.
- Field: image heights up to 5.42.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.42498 | 6 | 2.6431 | AMTIR4, asphere |
| 2 | 750.2383 | 10 | air |  |
| 3 | -49.07076 | 4.5 | 2.6431 | AMTIR4 |
| 4 | -86.2833 | 27.60546 | air | stop, asphere |
| 5 | 21.78942 | 5 | 2.6431 | AMTIR4 |
| 6 | 23.31248 | 11.76972 | air | asphere |
| 7 | infinity | 1 | 4.0038 | germanium |
| 8 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7739041 | 0 | 0 | 0 | 0 |
| 4 | 6.517522 | -2.9405054E-06 | 2.0090442E-09 | 6.3599093E-14 | 1.9619292E-15 |
| 6 | 1.586647 | 0 | 0 | 0 | 0 |

Diffractive terms, in mm of light path at 10 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -0.0001450067020227382 | -5.042695847704322e-07 | 2.4576999678568267e-09 | -2.88854322234051e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the detector window to the focus |  | 0 | mm | 0.1 | printed | Table 1A, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length was calculated: 48.74 mm. The light on the axis comes together 0.03 mm from the
  detector with a path difference of 0.22 wavelengths over the full 50 mm.
- Left out: the hole of about 19 mm for the visible lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

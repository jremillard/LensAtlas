# Optical disc lens, 3.01 mm, NA 0.55, made for a tilted disc

- lens: US5600494A/embodiment-1
- source: US5600494A
- example: Embodiment 1, table 1, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- half_field_deg: 0.6
- numerical_aperture: 0.55
- wavelength_um: 0.78
- reading: AI

## Description

A single aspheric lens that focuses a laser through the cover of an optical disc, by Asahi Kogaku
(Pentax). The coma of the lens is removed without the disc and the spherical aberration with it. So
the lens may stand askew to the disc without much harm. From the patent "Objective lens system of an
optical disk device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.311.
- Half field: 0.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.808 | 1.63 | 1.53677 / 55.6 | asphere |
| 2 | -10.366 | 1.299 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 / 29.9 | cover of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.51 | 2.101E-03 | -1.9669E-04 | -2.7167E-05 | -7E-05 |
| 2 | 0 | 1.8989E-02 | -9.0709E-03 | 2.0662E-03 | -1.9606E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.01204 | printed | head of the table |
| bf_lens | back focal length without the disc cover |  | 2.06 | mm | 0.012 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes at the d line are printed too.
- The back focal length of the lens alone, without the cover, is 2.061 mm in the table.
- The sines of the light at the disc and the errors of the sine condition are printed in tables of
  their own.
- The table was read by an AI from the text of the patent and traced before it was taken.

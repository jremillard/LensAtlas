# Telescope with steadied picture, about 7.9 times

- lens: US6392804B1/table-2
- source: US6392804B1
- example: Table 2 in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope with a steadied picture by Asahi Kogaku Kogyo Kabushiki Kaisha, about 7.9 times, from
the patent on image-blur correcting viewing optical systems. A part of the objective moves sideways
against shake. The prisms that turn the picture upright are drawn straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.039 | 4 | 1.51633 / 64.1 | element 1 |
| 2 | -85.52 | 2 | 1.60342 / 38 | element 2 |
| 3 | 109.137 | 27.63 | air |  |
| 4 | 53.307 | 4 | 1.49176 / 57.4 | element 3 |
| 5 | -1056.731 | 20 | air | asphere |
| 6 | infinity | 34 | 1.56883 / 56.3 | prism, drawn straight |
| 7 | infinity | 2 | air |  |
| 8 | infinity | 32 | 1.56883 / 56.3 | prism, drawn straight |
| 9 | infinity | 5.8 | air |  |
| 10 | -11.271 | 4 | 1.49176 / 57.4 | element 4 |
| 11 | -27.245 | 13.47 | air | asphere |
| 12 | 23.936 | 6.77 | 1.49176 / 57.4 | element 5 |
| 13 | -10.075 | 0.7 | air | asphere |
| 14 | -11.19 | 2 | 1.58547 / 29.9 | element 6 |
| 15 | 25.294 | 0.2 | air |  |
| 16 | 24.157 | 6.2 | 1.49176 / 57.4 | element 7 |
| 17 | -15.26 | 0.5 | air |  |
| 18 | 22.703 | 3.5 | 1.60311 / 60.7 | element 8 |
| 19 | -75.123 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 5.404E-07 | 0 |
| 11 | 0 | -1.712E-04 | -5.402E-07 |
| 13 | -1 | -4.6E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_ratio | height of a ray parallel to the axis at surface 4, divided by its height at surface 1 | paraxial | 0.902 |  | 0.006 | printed | condition (3) in Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 7.940; the light reaches the eye with -0.99
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The magnification is not printed in the table; the number in the title is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

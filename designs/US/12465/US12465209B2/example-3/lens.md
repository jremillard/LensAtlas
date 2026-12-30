# Pupil relay for a fundus scanner, 6 elements

- lens: US12465209B2/example-3
- source: US12465209B2
- example: Example 3, in text.md
- type: ophthalmic lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.3846
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Nikon from a patent on ophthalmic devices that scan the fundus of the eye. It images
the pupil of the scanner into the pupil of the eye. It has 6 elements and one aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.3 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.2756.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7928.234 | 10 | 1.79504 / 28.69 | element 1 |
| 2 | 50 | 17 | 1.62374 / 47 | element 2 |
| 3 | -75.474 | 80.55 | air |  |
| 4 | -110.685 | 13 | 1.5725 / 57.29 | element 3 |
| 5 | -63.363 | 117.1 | air |  |
| 6 | 62.316 | 27.76 | 1.49782 / 82.57 | element 4 |
| 7 | -44.247 | 4 | 1.86074 / 23.07 | element 5 |
| 8 | -138.182 | 0.5 | air |  |
| 9 | 61.061 | 10 | 1.85108 / 40.12 | element 6 |
| 10 | -726.009 | 38 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.3E-06 | -5.27E-09 | 2.69E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 38 | mm | 1.5 | printed | lens table of Example 3 in text.md |
| m | magnification of the pupil, 1/2.6 |  | -0.3846 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture given here is the scanning angle of the last table, 32 degrees in all: every ray from
  the middle of the scanning pupil should meet the middle of the eye pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Pupil relay for a fundus scanner, 7 elements

- lens: US12465209B2/example-2
- source: US12465209B2
- example: Example 2, in text.md
- type: ophthalmic lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.3846
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Nikon from a patent on ophthalmic devices that scan the fundus of the eye. It images
the pupil of the scanner into the pupil of the eye. It has 7 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 80.08 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.2756.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3545.072 | 10 | 1.80518 / 25.44 | element 1 |
| 2 | 120.964 | 17 | 1.56384 / 60.7 | element 2 |
| 3 | -126.62 | 33.65 | air |  |
| 4 | -450.302 | 13 | 1.5186 / 69.89 | element 3 |
| 5 | -84.218 | 156.84 | air |  |
| 6 | 1651.717 | 15 | 1.5186 / 69.89 | element 4 |
| 7 | -71.505 | 0.5 | air |  |
| 8 | 110.291 | 20 | 1.56384 / 60.7 | element 5 |
| 9 | -45.069 | 4 | 1.86074 / 23.07 | element 6 |
| 10 | 2389.739 | 0.5 | air |  |
| 11 | 45.19 | 10 | 1.85026 / 32.35 | element 7 |
| 12 | 172.145 | 38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 38 | mm | 1.5 | printed | lens table of Example 2 in text.md |
| m | magnification of the pupil, 1/2.6 |  | -0.3846 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture given here is the scanning angle of the last table, 32 degrees in all: every ray from
  the middle of the scanning pupil should meet the middle of the eye pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Pupil relay for a fundus scanner, 7 elements

- lens: US12465209B2/example-4
- source: US12465209B2
- example: Example 4, in text.md
- type: ophthalmic lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.5263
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

- Object at a distance of 64.44 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3231.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150.364 | 3.9 | 1.801 / 34.92 | element 1 |
| 2 | 74.627 | 15.3 | 1.60311 / 60.59 | element 2 |
| 3 | -57.127 | 0.5 | air |  |
| 4 | 310.877 | 10 | 1.804 / 46.59 | element 3 |
| 5 | -171.831 | 129.64 | air |  |
| 6 | 234.391 | 17 | 1.754998 / 52.32 | element 4 |
| 7 | -54.79 | 4 | 1.80518 / 25.44 | element 5 |
| 8 | -449.748 | 0.5 | air |  |
| 9 | 67.299 | 11.7 | 1.713 / 53.95 | element 6 |
| 10 | 1197.919 | 0.5 | air |  |
| 11 | 33.345 | 8.2 | 1.754998 / 52.32 | element 7 |
| 12 | 46.636 | 33.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 33.42 | mm | 1.5 | printed | lens table of Example 4 in text.md |
| m | magnification of the pupil, 1/1.9 |  | -0.5263 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture given here is the scanning angle of the last table, 37.7 degrees in all: every ray
  from the middle of the scanning pupil should meet the middle of the eye pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.

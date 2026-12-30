# Pupil relay for a fundus scanner, 7 elements

- lens: US12465209B2/example-1
- source: US12465209B2
- example: Example 1, in text.md
- type: ophthalmic lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.4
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

- Object at a distance of 128.74 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.2756.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 569.129 | 10 | 1.86074 / 23.07 | element 1 |
| 2 | 151.885 | 17 | 1.61772 / 49.81 | element 2 |
| 3 | -123.798 | 37.16 | air |  |
| 4 | 170.662 | 13 | 1.49782 / 82.57 | element 3 |
| 5 | -460.407 | 117.1 | air |  |
| 6 | 167.1 | 17 | 1.49782 / 82.57 | element 4 |
| 7 | -58.441 | 4 | 1.86074 / 23.07 | element 5 |
| 8 | -318.269 | 0.5 | air |  |
| 9 | 104.135 | 12 | 1.49782 / 82.57 | element 6 |
| 10 | -147.471 | 0.5 | air |  |
| 11 | 33 | 10 | 1.801 / 34.92 | element 7 |
| 12 | 56.338 | 33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 33 | mm | 1.5 | printed | lens table of Example 1 in text.md |
| m | magnification of the pupil, 1/2.5 |  | -0.4 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture given here is the scanning angle of the last table, 32 degrees in all: every ray from
  the middle of the scanning pupil should meet the middle of the eye pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.

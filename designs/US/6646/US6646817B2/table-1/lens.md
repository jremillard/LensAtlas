# Optical pickup lens, 2 elements, 3.598 mm, f/0.833

- lens: US6646817B2/table-1
- source: US6646817B2
- example: Table 1 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.598
- f_number: 0.833
- wavelength_um: 0.65
- reading: AI

## Description

An optical pickup lens by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for optical
recording media and optical pickup apparatus using the same". It has 2 elements and 2 aspheric
surfaces. The focal length is 3.598 mm at f/0.833.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.32.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last surface stands at the paraxial
  focus, behind the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6576 | 2.8 | 1.6933 | element 1, asphere |
| 2 | -2.3403 | 0.2 | 1.69273 | element 2 |
| 3 | -22.0422 | 1.55533 | air | asphere |
| 4 | infinity | 0.6 | 1.58 | plate |
| 5 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 3.651604849E-03 | 8.849215538E-05 | 6.966383926E-06 | -2.584690036E-06 |
| 3 | -1 | 8.543160379E-03 | -2.747241378E-03 | 3.731236055E-04 | -1.635188327E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.598 | mm | 0.0144 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the CD-R (780 nm, cover plate 1.2 mm, beam diameter 3.23 mm) the patent prints a focal length
  of 3.583 mm. The indices for that are in text.md; with them the focal length follows to 0.001 mm.
- The text gives the cover plate of the DVD as 0.6 mm thick with an index of 1.58. Its place is not
  printed.
- The printed K ("eccentricity") is 1 + K: only then is light on the axis sharp (within 0.006 mm
  instead of 0.9 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.

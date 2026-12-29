# Symmetric copying lens for full size, f = 599.04 mm, F/11

- lens: US5388003A/example-6
- source: US5388003A
- example: example 6 (Table 6), in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 599.04
- f_number: 11.0
- half_field_deg: 12
- magnification: -1.0
- wavelength_um: 0.4861
- reading: AI

## Description

A long lens with six elements for making printing plates, by Asahi (Pentax). It copies a flat
original at full size (1:1) and is almost a mirror image of itself around its middle, which takes
away distortion and side color. It is corrected for blue and violet light, to which the plates are
sensitive. The table runs from the original to the plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the F line (486 nm), the Abbe number is as printed. The text has the
  indices for the g, C and d lines too.

## System

- Object at a distance of 1134.1 from surface 1.
- Stop: 29.96 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.658 | 8.5 | 1.73689 / 37.9 |  |
| 2 | 300.011 | 0.5 | air |  |
| 3 | 105.634 | 13 | 1.62757 / 60.3 |  |
| 4 | 4512.049 | 2.92 | air |  |
| 5 | 2332.373 | 7 | 1.6231 / 44.2 |  |
| 6 | 87.569 | 59.92 | air |  |
| 7 | -87.569 | 7 | 1.6231 / 44.2 |  |
| 8 | -2332.373 | 2.92 | air |  |
| 9 | -4512.049 | 13 | 1.62757 / 60.3 |  |
| 10 | -105.634 | 0.5 | air |  |
| 11 | -300.011 | 8.5 | 1.73689 / 37.9 |  |
| 12 | -200.658 | 1134.107 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 599.04 | mm | 2.4 | printed | Table 6 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 6 in text.md |
| bf | paraxial image from the last surface of the table |  | 1134.17 | mm | 4.54 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the original is not printed. It is calculated from the magnification of -1.
- Stop: the text says that the lens is completely symmetrical to a stop, so it is in the middle of
  the central air space.
- The table was read by an AI from the text of the patent and traced before it was taken.

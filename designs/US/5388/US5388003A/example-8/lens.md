# Symmetric copying lens for full size, f = 599.2 mm, F/11

- lens: US5388003A/example-8
- source: US5388003A
- example: example 8 (Table 8), in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 599.2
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

- Object at a distance of 1138.6 from surface 1.
- Stop: 19.88 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.368 | 12 | 1.57464 / 71.3 |  |
| 2 | 251.725 | 1.5 | air |  |
| 3 | 193.485 | 8 | 1.53933 / 48.9 |  |
| 4 | 73.228 | 10.8 | air |  |
| 5 | 102.28 | 7 | 1.75566 / 44.8 |  |
| 6 | 115 | 39.76 | air |  |
| 7 | -115 | 7 | 1.75566 / 44.8 |  |
| 8 | -102.28 | 10.8 | air |  |
| 9 | -73.228 | 8 | 1.53933 / 48.9 |  |
| 10 | -193.485 | 1.5 | air |  |
| 11 | -251.725 | 12 | 1.57464 / 71.3 |  |
| 12 | -91.368 | 1138.656 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 599.2 | mm | 2.4 | printed | Table 8 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 8 in text.md |
| bf | paraxial image from the last surface of the table |  | 1138.66 | mm | 4.55 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the original is not printed. It is calculated from the magnification of -1.
- Stop: the text says that the lens is completely symmetrical to a stop, so it is in the middle of
  the central air space.
- The table was read by an AI from the text of the patent and traced before it was taken.

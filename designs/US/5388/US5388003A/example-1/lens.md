# Symmetric copying lens for full size, f = 599 mm, F/11

- lens: US5388003A/example-1
- source: US5388003A
- example: example 1 (Table 1), in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 599.0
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

- Object at a distance of 1134.8 from surface 1.
- Stop: 37.135 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.935 | 6.5 | 1.81994 / 40.9 |  |
| 2 | 168.626 | 0.5 | air |  |
| 3 | 100.408 | 8 | 1.62757 / 60.3 |  |
| 4 | 587.154 | 1.87 | air |  |
| 5 | 496.672 | 5 | 1.6231 / 44.2 |  |
| 6 | 80.121 | 74.27 | air |  |
| 7 | -80.121 | 5 | 1.6231 / 44.2 |  |
| 8 | -496.672 | 1.87 | air |  |
| 9 | -587.154 | 8 | 1.62757 / 60.3 |  |
| 10 | -100.408 | 0.5 | air |  |
| 11 | -168.626 | 6.5 | 1.81994 / 40.9 |  |
| 12 | -126.935 | 1134.771 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 599 | mm | 2.4 | printed | Table 1 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 1 in text.md |
| bf | paraxial image from the last surface of the table |  | 1134.91 | mm | 4.54 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the original is not printed. It is calculated from the magnification of -1.
- Stop: the text says that the lens is completely symmetrical to a stop, so it is in the middle of
  the central air space.
- The table was read by an AI from the text of the patent and traced before it was taken.

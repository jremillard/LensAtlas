# Symmetric copying lens for full size, f = 599.06 mm, F/11

- lens: US5388003A/example-3
- source: US5388003A
- example: example 3 (Table 3), in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 599.06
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

- Object at a distance of 1135.2 from surface 1.
- Stop: 37.11 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.183 | 6.5 | 1.81719 / 35 |  |
| 2 | 197.561 | 0.5 | air |  |
| 3 | 88.274 | 8 | 1.62757 / 60.3 |  |
| 4 | 567.52 | 1.89 | air |  |
| 5 | 490.298 | 5 | 1.6231 / 44.2 |  |
| 6 | 75.615 | 74.22 | air |  |
| 7 | -75.615 | 5 | 1.6231 / 44.2 |  |
| 8 | -490.298 | 1.89 | air |  |
| 9 | -567.52 | 8 | 1.62757 / 60.3 |  |
| 10 | -88.274 | 0.5 | air |  |
| 11 | -197.561 | 6.5 | 1.81719 / 35 |  |
| 12 | -153.183 | 1135.236 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 599.06 | mm | 2.4 | printed | Table 3 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 3 in text.md |
| bf | paraxial image from the last surface of the table |  | 1135.07 | mm | 4.54 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the original is not printed. It is calculated from the magnification of -1.
- Stop: the text says that the lens is completely symmetrical to a stop, so it is in the middle of
  the central air space.
- The table was read by an AI from the text of the patent and traced before it was taken.

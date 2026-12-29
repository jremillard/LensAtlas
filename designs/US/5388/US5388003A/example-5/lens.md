# Symmetric copying lens for full size, f = 598.77 mm, F/11

- lens: US5388003A/example-5
- source: US5388003A
- example: example 5 (Table 5), in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 598.77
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

- Object at a distance of 1138.5 from surface 1.
- Stop: 27.97 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195 | 8.5 | 1.84982 / 37.2 |  |
| 2 | 273.8 | 0.54 | air |  |
| 3 | 111.252 | 13 | 1.62757 / 60.3 |  |
| 4 | -4593.852 | 1.99 | air |  |
| 5 | -13639.246 | 7 | 1.6231 / 44.2 |  |
| 6 | 92.3 | 55.94 | air |  |
| 7 | -92.3 | 7 | 1.6231 / 44.2 |  |
| 8 | 13639.246 | 1.99 | air |  |
| 9 | 4593.852 | 13 | 1.62757 / 60.3 |  |
| 10 | -111.252 | 0.54 | air |  |
| 11 | -273.8 | 8.5 | 1.84982 / 37.2 |  |
| 12 | -195 | 1138.534 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 598.77 | mm | 2.4 | printed | Table 5 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 5 in text.md |
| bf | paraxial image from the last surface of the table |  | 1138.52 | mm | 4.55 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the original is not printed. It is calculated from the magnification of -1.
- Stop: the text says that the lens is completely symmetrical to a stop, so it is in the middle of
  the central air space.
- The table was read by an AI from the text of the patent and traced before it was taken.

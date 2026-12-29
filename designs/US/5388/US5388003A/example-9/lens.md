# Symmetric copying lens for full size, f = 598.98 mm, F/11

- lens: US5388003A/example-9
- source: US5388003A
- example: example 9 (Table 9), in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 598.98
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

- Object at a distance of 1139.1 from surface 1.
- Stop: 20.4 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.479 | 12 | 1.57464 / 71.3 |  |
| 2 | 283.153 | 1.5 | air |  |
| 3 | 233.901 | 8 | 1.55654 / 45.8 |  |
| 4 | 74.955 | 10 | air |  |
| 5 | 109.83 | 7 | 1.81719 / 35 |  |
| 6 | 128.083 | 40.8 | air |  |
| 7 | -128.083 | 7 | 1.81719 / 35 |  |
| 8 | -109.83 | 10 | air |  |
| 9 | -74.955 | 8 | 1.55654 / 45.8 |  |
| 10 | -233.901 | 1.5 | air |  |
| 11 | -283.153 | 12 | 1.57464 / 71.3 |  |
| 12 | -91.479 | 1139.115 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 598.98 | mm | 2.4 | printed | Table 9 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 9 in text.md |
| bf | paraxial image from the last surface of the table |  | 1139.11 | mm | 4.56 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the original is not printed. It is calculated from the magnification of -1.
- Stop: the text says that the lens is completely symmetrical to a stop, so it is in the middle of
  the central air space.
- The table was read by an AI from the text of the patent and traced before it was taken.

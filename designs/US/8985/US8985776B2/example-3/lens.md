# Projection lens, 6 elements, 17.29 mm

- lens: US8985776B2/example-3
- source: US8985776B2
- example: Example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.29
- half_field_deg: 15.2074
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sypro Optics from the patent "Projection objective having four groups for
projecting light onto a projection surface and a projector including the projection objective". It
has 6 elements with spherical surfaces only. The focal length is 17.29 mm, with a half field of
15.2074 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 900 from surface 1.
- Stop: 0.594 behind surface 3, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 15.2074400097 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.1 | 6.81 | 1.84666 / 23.8 |  |
| 2 | 4.23 | 2.413 | air |  |
| 3 | 11.06 | 4.55 | 1.6935 / 50.8 |  |
| 4 | -4.77 | 0.54 | 1.5927 / 35.3 |  |
| 5 | 9.67 | 2.38 | air |  |
| 6 | -9.7 | 1.81 | 1.6516 / 58.6 |  |
| 7 | -8.26 | 0.1 | air |  |
| 8 | 54.79 | 3.79 | 1.618 / 63.3 |  |
| 9 | -10.34 | 0.5 | air |  |
| 10 | infinity | 0.7 | 1.51007 / 63.4 | plane plate |
| 11 | infinity | 12.41 | air |  |
| 12 | 20.89 | 1.6 | 1.84666 / 23.8 |  |
| 13 | 48.92 | 0.8 | air |  |
| 14 | infinity | 0.62 | 1.51007 / 63.4 | plane plate |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.29 | mm | 0.0692 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.

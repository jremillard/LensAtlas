# Lighting unit next to the objective of a fluorescence stereo microscope, f = 90 mm

- lens: US6809861B2/table-5
- source: US6809861B2
- example: Table 5
- type: microscope illuminator
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.0
- numerical_aperture: 0.111
- wavelength_um: 0.48
- reading: AI

## Description

The end unit of a fluorescence lighting system for a stereo microscope by Olympus. It stands next to
the objective and sends the exciting light under an angle to the sample, so that no exciting light
runs through the observing lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 480 nm, the color of the exciting light. The Abbe number is for the d line.

## System

- Object at infinity.
- Stop: surface 2.
- Aperture: 19.98 mm diameter at the stop.
- Half field: 9.90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | infinity | -10 | air | entrance pupil, stop |
| 3 | 55.145 | 2.5 | 1.60711 / 39.21 |  |
| 4 | 27.637 | 11 | air |  |
| 5 | infinity | 15 | 1.52236 / 64.14 |  |
| 6 | infinity | 15 | 1.52236 / 64.14 |  |
| 7 | infinity | 5 | air |  |
| 8 | infinity | 8.5 | 1.49267 / 70.23 |  |
| 9 | -41.831 | 8 | air |  |
| 10 | infinity | 16 | 1.52236 / 64.14 |  |
| 11 | infinity | 16 | 1.52236 / 64.14 |  |
| 12 | infinity | 6.5 | air |  |
| 13 | 119.5 | 8.5 | 1.49267 / 70.23 |  |
| 14 | infinity | 3.5 | air |  |
| 15 | infinity | 16 | 1.52236 / 64.14 |  |
| 16 | infinity | 16 | 1.52236 / 64.14 |  |
| 17 | infinity | 78 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lamp is not in focus on the sample; the sample lies near the focus of parallel light, so that
  every point of the lamp spreads over the sample.
- Aperture: twice the focal length times the printed numerical aperture at the sample for the
  highest magnification. Field: the lit area at the lowest magnification is 26.19 mm wide (31.4 mm
  in this table).
- The table was read by an AI from the text of the patent and traced before it was taken.

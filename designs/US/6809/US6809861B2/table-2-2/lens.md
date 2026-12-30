# Lighting unit next to the objective of a fluorescence stereo microscope, f = 95 mm

- lens: US6809861B2/table-2-2
- source: US6809861B2
- example: Table 2-2
- type: microscope illuminator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 95.0
- numerical_aperture: 0.106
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
- Stop: surface 5.
- Aperture: 20.14 mm diameter at the stop.
- Half field: 7.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 11 | 1.52236 / 64.14 | mirror surface of a prism, unfolded |
| 3 | infinity | 11 | 1.52236 / 64.14 |  |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 5.5 | air | entrance pupil, stop |
| 6 | 143.595 | 24.19 | 1.52236 / 64.14 |  |
| 7 | -502.795 | 1.1 | air |  |
| 8 | 62.528 | 25.19 | 1.59637 / 61.14 |  |
| 9 | 142.471 | 65 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95 | mm | 0.38 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lamp is not in focus on the sample; the sample lies near the focus of parallel light, so that
  every point of the lamp spreads over the sample.
- Aperture: twice the focal length times the printed numerical aperture at the sample for the
  highest magnification. Field: the lit area at the lowest magnification is 26.19 mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.

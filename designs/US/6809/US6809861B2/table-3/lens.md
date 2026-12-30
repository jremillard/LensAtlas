# Lighting unit next to the objective of a fluorescence stereo microscope, f = 75 mm

- lens: US6809861B2/table-3
- source: US6809861B2
- example: Table 3
- type: microscope illuminator
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.0
- numerical_aperture: 0.133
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
- Aperture: 19.95 mm diameter at the stop.
- Half field: 9.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 11 | 1.52236 / 64.14 |  |
| 3 | infinity | 11 | 1.52236 / 64.14 | mirror surface of a prism, unfolded |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 5 | air | entrance pupil, stop |
| 6 | -267.205 | 6.5 | 1.60711 / 39.21 |  |
| 7 | 30.132 | 9.6 | air |  |
| 8 | -185.589 | 3.5 | 1.52236 / 64.14 |  |
| 9 | -37.565 | 6.2 | air |  |
| 10 | -530.378 | 5.5 | 1.52236 / 64.14 |  |
| 11 | -31.387 | 0 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 8 | air |  |
| 14 | infinity | 10 | 1.52236 / 64.14 | wedge prism, listed as a plane plate |
| 15 | infinity | 10 | air |  |
| 16 | infinity | 15 | 1.52236 / 64.14 | wedge prism, listed as a plane plate |
| 17 | infinity | 50 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75 | mm | 0.3 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two wedge prisms tilt the light. The table gives no angles, so they are plane plates here.
- The lamp is not in focus on the sample; the sample lies near the focus of parallel light, so that
  every point of the lamp spreads over the sample.
- Aperture: twice the focal length times the printed numerical aperture at the sample for the
  highest magnification. Field: the lit area at the lowest magnification is 26.19 mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.

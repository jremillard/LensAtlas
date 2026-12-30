# Lighting unit next to the objective of a fluorescence stereo microscope, f = 90 mm

- lens: US6809861B2/table-4
- source: US6809861B2
- example: Table 4
- type: microscope illuminator
- elements: 5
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
- Half field: 8.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | infinity | 0.3 | air | entrance pupil, stop |
| 3 | 45.934 | 3.03 | 1.60711 / 39.21 |  |
| 4 | 22.89 | 9.9669 | air |  |
| 5 | infinity | 15 | 1.52236 / 64.14 |  |
| 6 | infinity | 15 | 1.52236 / 64.14 | mirror surface of the prism, unfolded |
| 7 | infinity | 10.1469 | air |  |
| 8 | 81.341 | 3.97 | 1.60711 / 39.21 |  |
| 9 | 52.686 | 8.13 | 1.49267 / 70.23 |  |
| 10 | -46.635 | 1 | air |  |
| 11 | infinity | 20 | 1.52236 / 64.14 | wedge prism, listed as a plane plate |
| 12 | infinity | -25 | 1.52236 / 64.14 | wedge prism, listed as a plane plate |
| 13 | infinity | 17.37 | 1.52236 / 64.14 | wedge prism, listed as a plane plate |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 65.1798 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light first runs to the left and is turned round by the prism. The table is unfolded here, so
  the radii and distances in front of the mirror have the other sign.
- The wedge prisms are plane plates here. The negative thickness of surface 12 is printed.
- In this table the focus of parallel light lies 61 mm behind the printed sample plane, in the other
  tables it is close to it. So one of the plane distances may be misprinted. The focal length does
  not depend on them.
- The lamp is not in focus on the sample; the sample lies near the focus of parallel light, so that
  every point of the lamp spreads over the sample.
- Aperture: twice the focal length times the printed numerical aperture at the sample for the
  highest magnification. Field: the lit area at the lowest magnification is 26.19 mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.

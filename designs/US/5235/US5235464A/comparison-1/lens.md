# Gradient-index lens, 1 element, 20 mm, f/2

- lens: US5235464A/comparison-1
- source: US5235464A
- example: comparison 1 of the patent
- type: gradient-index lens
- elements: 1
- surfaces: plane
- materials: gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2
- half_field_deg: 0
- wavelength_um: 0.5875618
- reading: AI

## Description

A flat plate that focuses only by its gradient index, from the patent "Lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴, with r the distance from the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Fields, field angle in deg, in y: 0.
- Wavelengths: 0.5875618, 0.6562725, 0.4861327 um. The main one is 0.5875618 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop |
| 2 | sphere | infinity | 10 | gradient 1 |  |
| 3 | sphere | infinity | 17.0193 | air | to the image |
| 4 | sphere | infinity |  |  | image |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.72151 | -2.6321E-03 | 1.9674E-06 |
| 1 | 0.6562725 | 1.71436 | -2.5882E-03 | 1.9674E-06 |
| 1 | 0.4861327 | 1.73904 | -2.7345E-03 | 1.9674E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.0 | mm | 0.08 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The gradient terms at the lines C and F were added after a second look at the text.
- The patent does not print the focus or an aperture stop. The image is at the paraxial focus, and
  the stop is at the front surface.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- A second AI compared the numbers with the source and corrected: tolerance of the
  focal length (0.08 instead of 0.51), because the patent prints 20.0.

# Endoscope objective, 3 elements

- lens: US8724230B2/example-1-close-up
- source: US8724230B2
- example: Example 1, close-up observation (meniscus lens in), in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Endoscope objective optical
system". It has 3 elements with spherical surfaces only. A meniscus lens is moved into the beam to
see near objects sharply. This is the state with it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.439 from surface 1.
- Stop: surface 5.
- Aperture: 0.296 mm diameter at the stop.
- Field: object heights up to 10.727.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.527 | 1.883 / 40.8 | plane plate |
| 2 | infinity | 0.148 | air |  |
| 3 | -1.455 | 0.422 | 1.883 / 40.8 | element 1 |
| 4 | -1.569 | 0.063 | air |  |
| 5 | infinity | 0.063 | air | stop |
| 6 | infinity | 0.904 | 1.883 / 40.8 | element 2 |
| 7 | -1.643 | 0.354 | air |  |
| 8 | 1.564 | 1.635 | 1.883 / 40.8 | element 3 |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface of the table | object at 8.439 mm | 0 | mm | 0.035 | printed | lens data of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The patent prints 0.148 for the stop. It is taken as the radius, as for example 6 of this patent,
  where only that gives the printed effective f-number.
- The table was read by an AI from the text of the patent and traced before it was taken.

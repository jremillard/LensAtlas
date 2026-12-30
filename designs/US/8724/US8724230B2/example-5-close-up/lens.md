# Endoscope objective, 5 elements

- lens: US8724230B2/example-5-close-up
- source: US8724230B2
- example: Example 5, close-up observation (meniscus lens in), in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 52.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Endoscope objective optical
system". It has 5 elements with spherical surfaces only. A meniscus lens is moved into the beam to
see near objects sharply. This is the state with it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3.305 from surface 1.
- Stop: surface 5.
- Aperture: 0.364 mm diameter at the stop.
- Half field: 52.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.33 | 1.883 / 40.8 | element 1 |
| 2 | 0.644 | 0.376 | air |  |
| 3 | 3.038 | 1.474 | 1.67 / 47.2 | element 2 |
| 4 | -1.172 | 0.025 | air |  |
| 5 | infinity | 0.025 | air | stop |
| 6 | infinity | 0.124 | air |  |
| 7 | 0.885 | 0.248 | 1.883 / 40.8 | element 3 |
| 8 | 0.766 | 0.628 | air |  |
| 9 | 3.332 | 1.105 | 1.729 / 54.7 | element 4 |
| 10 | -1.194 | 0.33 | 1.923 / 18.9 | element 5 |
| 11 | -3.244 | 0.083 | air |  |
| 12 | infinity | 0.256 | 1.494 / 75 | plane plate |
| 13 | infinity | 0.556 | air |  |
| 14 | infinity | 0.62 | 1.516 / 64.1 | plane plate |
| 15 | infinity | 0.008 | 1.51 / 64.1 | plane plate |
| 16 | infinity | 0.537 | 1.504 / 60 | plane plate |
| 17 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface of the table | object at 3.305 mm | 0 | mm | 0.035 | printed | lens data of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints focal lengths of 1.000 and 1.015 mm; the table gives 1.036 and 1.100 mm. In both
  states the image falls on the printed image plane, so the table is taken as right.
- The image lies on the back of the last glass plate.
- The patent prints 0.182 for the stop. It is taken as the radius, as for example 6 of this patent,
  where only that gives the printed effective f-number.
- The table was read by an AI from the text of the patent and traced before it was taken.

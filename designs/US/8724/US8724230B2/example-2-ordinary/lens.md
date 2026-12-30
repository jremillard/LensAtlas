# Endoscope objective, 4 elements, 1 mm

- lens: US8724230B2/example-2-ordinary
- source: US8724230B2
- example: Example 2, ordinary observation (meniscus lens taken out), in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Endoscope objective optical
system". It has 4 elements with spherical surfaces only. The focal length is 1 mm. A meniscus lens
is moved into the beam to see near objects sharply. This is the state without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.149 from surface 1.
- Stop: surface 5.
- Aperture: 0.244 mm diameter at the stop.
- Field: object heights up to 9.944.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.204 | 1.768 / 72.2 | element 1 |
| 2 | 0.771 | 0.4 | air |  |
| 3 | 1.658 | 0.468 | 1.923 / 18.9 | element 2 |
| 4 | 6.385 | 0.6 | air |  |
| 5 | infinity | 0.031 | air | stop |
| 6 | infinity | 0.412 | 1.772 / 49.6 | element 3 |
| 7 | -1.058 | 0.051 | air |  |
| 8 | infinity | 0.408 | 1.523 / 58.5 | plane plate |
| 9 | infinity | 0.031 | air |  |
| 10 | infinity | 0.612 | 1.523 / 75 | plane plate |
| 11 | infinity | 0.424 | air |  |
| 12 | 4.279 | 0.877 | 1.523 / 64.1 | element 4 |
| 13 | infinity | 0.02 | 1.51 / 63.8 | plane plate |
| 14 | infinity | 0.408 | 1.611 / 50.2 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.007 | printed | lens data of Example 2 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 10.149 mm | 0.408 | mm | 0.035 | printed | lens data of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The patent prints 0.122 for the stop. It is taken as the radius, as for example 6 of this patent,
  where only that gives the printed effective f-number.
- The space where the meniscus lens was is filled with air.
- The table was read by an AI from the text of the patent and traced before it was taken.

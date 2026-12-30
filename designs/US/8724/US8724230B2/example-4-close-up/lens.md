# Endoscope objective, 5 elements, 0.975 mm

- lens: US8724230B2/example-4-close-up
- source: US8724230B2
- example: Example 4, close-up observation (meniscus lens in), in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.975
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Endoscope objective optical
system". It has 5 elements with spherical surfaces only. The focal length is 0.975 mm. A meniscus
lens is moved into the beam to see near objects sharply. This is the state with it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.927 from surface 1.
- Stop: surface 5.
- Aperture: 0.216 mm diameter at the stop.
- Field: object heights up to 5.646.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.223 | 1.768 / 71.7 | element 1 |
| 2 | 0.831 | 0.404 | air |  |
| 3 | -1.873 | 0.264 | 1.883 / 40.8 | element 2 |
| 4 | -1.845 | 0.039 | air |  |
| 5 | infinity | 0.023 | air | stop |
| 6 | infinity | 0.33 | air |  |
| 7 | infinity | 0.701 | 1.883 / 40.8 | element 3 |
| 8 | -1.125 | 0.046 | air |  |
| 9 | 3.066 | 0.752 | 1.518 / 58.9 | element 4 |
| 10 | -0.894 | 0.231 | 1.923 / 18.9 | element 5 |
| 11 | -3.185 | 0.739 | air |  |
| 12 | infinity | 0.239 | 1.523 / 58.6 | plane plate |
| 13 | infinity | 0.023 | air |  |
| 14 | infinity | 0.239 | 1.51 / 75 | plane plate |
| 15 | infinity | 0.039 | air |  |
| 16 | infinity | 0.385 | 1.516 / 64.1 | plane plate |
| 17 | infinity | 0.015 | 1.51 / 64.1 | plane plate |
| 18 | infinity | 0.501 | 1.506 / 50.2 | plane plate |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.975 | mm | 0.007 | printed | lens data of Example 4 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 2.927 mm | 0 | mm | 0.035 | printed | lens data of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints the radii of surfaces 3, 4, 8, 10 and 11 without a minus sign. Example 6,
  which has nearly the same lens, prints them as negative (-1.873, -1.845, -1.124, -0.894 and
  -3.183), and only so the printed focal lengths follow from the table.
- The image lies on the back of the last glass plate.
- The patent prints 0.108 for the stop. It is taken as the radius, as for example 6 of this patent,
  where only that gives the printed effective f-number.
- The table was read by an AI from the text of the patent and traced before it was taken.

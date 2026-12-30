# Microscope eyepiece 12X, 4 elements, 20.825 mm

- lens: US3975088A/table-2
- source: US3975088A
- example: Table II
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.825
- half_field_deg: 25.65
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope eyepiece of the American Optical Corporation with a magnification of about 12 times. A
single lens, a cemented pair and another single lens leave 18.5 mm between the last glass and the
eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent lists the lens from the microscope to the eye. It is turned round here, so that the
  light starts at the eye: the order is reversed and all radii have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.25.
- Half field: 25.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18.5 | air | stop |
| 2 | -602.1 | 6 | 1.588 / 61.19 | element 1 |
| 3 | -19.61 | 0.1 | air |  |
| 4 | 54.142 | 3 | 1.78446 / 25.75 | element 2 |
| 5 | 16.815 | 8.5 | 1.49776 / 66.9 | element 3 |
| 6 | -45.57 | 0.1 | air |  |
| 7 | 19.83 | 9 | 1.588 / 61.19 | element 4 |
| 8 | 23.29 | 9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.825 | mm | 0.0833 | printed | text before table II |
| bf | distance from the last surface to the image |  | 9 | mm | 0.036 | printed | table II, S_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point at the printed distance from the last lens.
- Field: an apparent field of view of about 51.3 degrees is printed.
- Table I prints the same lens in fractions of the focal length, with the indexes.
- Aperture: 1.25 mm is the largest exit pupil of the microscope, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

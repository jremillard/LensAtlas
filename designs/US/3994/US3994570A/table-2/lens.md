# Microscope eyepiece 10X, 3 elements, 25.01 mm

- lens: US3994570A/table-2
- source: US3994570A
- example: Table II
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.01
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope eyepiece of the American Optical Corporation with a magnification of about 10 times. A
single lens and a cemented pair are enough. 19.6 mm between the last glass and the eye leave room
for glasses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent lists the lens from the microscope to the eye. It is turned round here, so that the
  light starts at the eye: the order is reversed and all radii have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.56 | air | stop |
| 2 | infinity | 2.5 | 1.786 / 25.5 | element 1 |
| 3 | 29.57 | 6.84 | 1.517 / 64.5 | element 2 |
| 4 | -19.13 | 0.1 | air |  |
| 5 | 36.05 | 4.56 | 1.517 / 64.5 | element 3 |
| 6 | -80.15 | 23.44 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.01 | mm | 0.10004 | printed | text before table II |
| bf | distance from the last surface to the image |  | 23.44 | mm | 0.09376 | printed | table II, S_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point at the printed distance from the last lens.
- Field: an apparent field of view of about 44 degrees is printed.
- Table I prints the same lens in fractions of the focal length, with the indexes.
- The table was read by an AI from the text of the patent and traced before it was taken.

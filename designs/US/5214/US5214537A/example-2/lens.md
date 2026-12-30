# Achromatic disc objective of four lenses, NA 0.55

- lens: US5214537A/example-2
- source: US5214537A
- example: Example 2
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- half_field_deg: 1.3
- numerical_aperture: 0.55
- wavelength_um: 0.83
- reading: AI

## Description

An objective for magneto-optical disc drives: a cemented pair and two single lenses, all with simple
spherical surfaces. The pair keeps the focus in place when the wavelength of the laser changes. The
light goes through the cover glass of the disc, which is part of the table. From Asahi Kogaku
(Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 830 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.63.
- Half field: 1.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.854 | 1.3 | 1.56283 |  |
| 2 | -3.43 | 0.83 | 1.79350 |  |
| 3 | -25.235 | 0.05 | air |  |
| 4 | 5.175 | 1.17 | 1.56283 |  |
| 5 | -16.331 | 0.05 | air |  |
| 6 | 2.6 | 1.03 | 1.76030 |  |
| 7 | 5.46 | 1.48 | air | working distance |
| 8 | infinity | 1.2 | 1.51024 | cover glass, BK7 |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | data of the example |

## Printed but not compared

- The index and Abbe number at the d line, the glass names and the change of index with the
  wavelength. See [text.md](../text.md).

## Notes

- The index of the cover glass at 830 nm is not printed. 1.51024 is the catalog value of BK7.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Indirect ophthalmoscopy lens, 2 elements, 100 mm, f/1

- lens: US4176920A/table-1
- source: US4176920A
- example: Table 1 in text.md
- type: indirect ophthalmoscopy lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A indirect ophthalmoscopy lens by Canon Kabushiki Kaisha from the patent "Ophthalmoscopic system
with a wide angle objective lens". It has 2 elements with spherical surfaces only. The focal length
is 100 mm at f/1, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it. It is the pupil of
  the eye in front of the lens.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.05 | 24.01 | 1.617 / 62.8 | element 1 |
| 2 | -74.19 | 0.1 | air |  |
| 3 | 124.87 | 124.87 | 1.617 / 62.8 | element 2 |
| 4 | -124.87 | 45.09524 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 5 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surface is an asphere in the patent, but the text prints no aspheric terms. It stands
  here as a sphere.
- The focal length calculated from the table is 95.98 mm. The patent prints 100 mm, a rounded value.
- The table was read by an AI from the text of the patent and traced before it was taken.

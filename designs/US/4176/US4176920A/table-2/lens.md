# Indirect ophthalmoscopy lens, 3 elements, 100 mm, f/0.78

- lens: US4176920A/table-2
- source: US4176920A
- example: Table 2 in text.md
- type: indirect ophthalmoscopy lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.78
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

An indirect ophthalmoscopy lens by Canon Kabushiki Kaisha from the patent "Ophthalmoscopic system
with a wide angle objective lens". It has 3 elements. The focal length is 100 mm at f/0.78, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 83.54 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.54 | 22.28 | 1.617 / 62.8 | element 1 |
| 2 | -65.39 | 0.1 | air |  |
| 3 | -171.39 | 22.28 | 1.617 / 62.8 | element 2 |
| 4 | -119.67 | 0.1 | air |  |
| 5 | 150.38 | 150.38 | 1.617 / 62.8 | element 3 |
| 6 | -150.38 | 23.48888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 5 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye. The text puts it at the center of curvature of surface 1.
- The last surface is an asphere in the patent, but the text prints no aspheric terms. It stands
  here as a sphere.
- The focal length calculated from the table is 96.51 mm. The patent prints 100 mm, perhaps because
  terms of the asphere are missing.
- The table was read by an AI from the text of the patent and traced before it was taken.

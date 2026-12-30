# Camera lens, 4 elements, 1 mm, f/8

- lens: US4015897A/example-3
- source: US4015897A
- example: Example 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Four element lens system". It has
4 elements with spherical surfaces only. The focal length is 1 mm at f/8, with a half field of 21.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.018 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2453 | 0.089 | 1.491 / 57.8 | element 1 |
| 2 | 1.6903 | 0.002 | air |  |
| 3 | 0.3244 | 0.037 | 1.568 / 34.6 | element 2 |
| 4 | 0.1722 | 0.084 | air |  |
| 5 | -0.1722 | 0.037 | 1.568 / 34.6 | element 3 |
| 6 | -0.3244 | 0.001 | air |  |
| 7 | -1.6903 | 0.089 | 1.491 / 57.8 | element 4 |
| 8 | -0.2453 | 0.8331398 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.007 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 1.0057; the table is rounded to three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.

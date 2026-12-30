# Camera lens, 5 elements, 26 mm, f/1.7

- lens: US4093348A/example-2
- source: US4093348A
- example: Example 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 1.7
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta from the patent "Lens system with frontal aperture stop". It has 5 elements
with spherical surfaces only. The focal length is 26 mm at f/1.7, with a half field of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.99 | 4.569 | 1.7725 / 49.6 | element 1 |
| 2 | 243.494 | 4.686 | air |  |
| 3 | -17.104 | 0.85 | 1.733 / 28.24 | element 2 |
| 4 | 23.697 | 1.55 | air |  |
| 5 | -21.047 | 0.85 | 1.6398 / 34.65 | element 3 |
| 6 | 71.412 | 3.45 | 1.757 / 47.73 | element 4 |
| 7 | -13.146 | 0.15 | air |  |
| 8 | 26.746 | 4.123 | 1.78831 / 47.32 | element 5 |
| 9 | -411.188 | 18.37826 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in front of the lens. The patent prints no distance for it.
- The table was read by an AI from the text of the patent and traced before it was taken.

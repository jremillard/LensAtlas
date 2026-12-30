# Camera lens, 2 elements, 24 mm, f/11

- lens: US4932764A/example-1
- source: US4932764A
- example: Example 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 11
- half_field_deg: 38.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Optical system for use in photographic
devices". It has 2 elements with spherical surfaces only. The focal length is 24 mm at f/11, with a
half field of 38.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.56538 | 3.92 | 1.492 / 57.4 | element 1 |
| 2 | 7.11637 | 2.519 | air |  |
| 3 | infinity | 2.519 | air | stop |
| 4 | -5.33878 | 3.352 | 1.492 / 57.4 | element 2 |
| 5 | -5.14086 | 15.23801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved to a cylinder; its radius is not printed. The image plane here is flat, at the
  paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 2 elements, 36 mm, f/8

- lens: US4932764A/example-4
- source: US4932764A
- example: Example 4 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 8
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Optical system for use in photographic
devices". It has 2 elements with spherical surfaces only. The focal length is 36 mm at f/8, with a
half field of 31.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.244 | 2.5 | 1.492 / 57.4 | element 1 |
| 2 | 31.827 | 6.74 | air |  |
| 3 | infinity | 3.545 | air | stop |
| 4 | -12.837 | 2.047 | 1.492 / 57.4 | element 2 |
| 5 | -10.24 | 27.02102 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved to a cylinder; its radius is not printed. The image plane here is flat, at the
  paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

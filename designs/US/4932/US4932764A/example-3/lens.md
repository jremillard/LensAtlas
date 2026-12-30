# Camera lens, 2 elements, 25 mm, f/11

- lens: US4932764A/example-3
- source: US4932764A
- example: Example 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 11
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Optical system for use in photographic
devices". It has 2 elements with spherical surfaces only. The focal length is 25 mm at f/11, with a
half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0211 | 2 | 1.492 / 57.4 | element 1 |
| 2 | 29.428 | 3.795 | air |  |
| 3 | infinity | 1.495 | air | stop |
| 4 | -9.4498 | 1.633 | 1.59 / 30.9 | element 2 |
| 5 | -7.5687 | 21.07915 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 25.139). The
  printed focal length is rounded.
- The film is curved to a cylinder; its radius is not printed. The image plane here is flat, at the
  paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

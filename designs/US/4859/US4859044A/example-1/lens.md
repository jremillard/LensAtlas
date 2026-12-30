# Copying lens, 6 elements, 100 mm, f/4.5

- lens: US4859044A/example-1
- source: US4859044A
- example: Example 1, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: not given
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Large aperture lens system for use in a
copier". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 184.643 from surface 1.
- Stop: 2.543 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm, in y: 83.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.596 | 5.636 | 1.7859 / 44.2 | element 1 |
| 2 | 117.574 | 0.431 | air |  |
| 3 | 157.028 | 3.372 | 1.64769 / 33.8 | element 2 |
| 4 | 23.391 | 2.287 | air |  |
| 5 | 36.434 | 2.545 | 1.6935 / 50.81 | element 3 |
| 6 | 59.491 | 5.086 | air |  |
| 7 | -59.491 | 2.545 | 1.6935 / 50.81 | element 4 |
| 8 | -36.434 | 2.287 | air |  |
| 9 | -23.391 | 3.372 | 1.64769 / 33.8 | element 5 |
| 10 | -157.028 | 0.431 | air |  |
| 11 | -117.574 | 5.636 | 1.7859 / 44.2 | element 6 |
| 12 | -30.596 | 184.643 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the lens is symmetrical about the stop, says the text, so the stop is in the middle of the
  lens.
- Field: the patent prints an image height y of 83.1 mm. At 1:1 this is also the height of the
  object.
- Object distance: calculated from the printed magnification, -1, like the distance of the image.

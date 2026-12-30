# Objective for an image intensifier tube, with barrel distortion, 10 elements, 100 mm, f/1

- lens: US4178075A/example-2
- source: US4178075A
- example: Example 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.0
- half_field_deg: 25.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast objective for the flat input face of an image intensifier tube (night vision). A positive
singlet and a doublet in front, two separate elements in the middle, two doublets behind. A negative
element in front of the image flattens the field. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 12.65 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.764 | 11.5 | 1.784272 / 41.30 | element 1 |
| 2 | 426.423 | 0.5 | air |  |
| 3 | 124.141 | 22.44 | 1.788309 / 47.39 | element 2 |
| 4 | -238.359 | 5.88 | 1.698951 / 30.07 | element 3 |
| 5 | 215.33 | 16.648 | air |  |
| 6 | -173.697 | 6.255 | 1.647689 / 33.85 | element 4 |
| 7 | 84.938 | 11.559 | air |  |
| 8 | 135.873 | 13.183 | 1.696800 / 56.18 | element 5 |
| 9 | -413.673 | 14.164 | air |  |
| 10 | 104.714 | 28.61 | 1.696800 / 56.18 | element 6 |
| 11 | -180.357 | 5.004 | 1.584064 / 37.04 | element 7 |
| 12 | -582.824 | 0.5 | air |  |
| 13 | 195.284 | 32.537 | 1.696800 / 56.18 | element 8 |
| 14 | -70.124 | 5.004 | 1.698951 / 30.07 | element 9 |
| 15 | -391.939 | 17.069 | air |  |
| 16 | -77.91 | 4.003 | 1.917613 / 21.51 | element 10 |
| 17 | 667.205 | 3.729 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table of example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a barrel distortion of 5.7 percent for the edge of the field, on purpose: the
  lens works with a tube or eyepiece that distorts the other way. The traced image height fits to
  it.
- The claims print the same table again. Surface 16 has a radius of -77.911 there, -77.91 here.
- The table was read by an AI from the text of the patent and traced before it was taken.

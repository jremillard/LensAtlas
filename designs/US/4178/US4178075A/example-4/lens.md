# Objective for an image intensifier tube, with barrel distortion, 7 elements, 100 mm, f/1.4

- lens: US4178075A/example-4
- source: US4178075A
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.4
- half_field_deg: 20.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast objective for the flat input face of an image intensifier tube (night vision). One positive
element in front, two separate elements in the middle, a very wide air space of three quarters of
the focal length, a singlet and a doublet behind, and an angled prism that bends the light path
(drawn as a plate). A negative element in front of the image flattens the field. 7 elements, all
surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.5 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.271 | 14.684 | 1.748400 / 27.71 | element 1 |
| 2 | 116.87 | 37.968 | air |  |
| 3 | -133.776 | 5.13 | 1.748400 / 27.71 | element 2 |
| 4 | 106.926 | 5.99 | air |  |
| 5 | 1566.026 | 9.584 | 1.517421 / 52.20 | element 3 |
| 6 | -108.898 | 75.26 | air |  |
| 7 | 158.527 | 12.472 | 1.788309 / 47.39 | element 4 |
| 8 | -1431.138 | 5.775 | air |  |
| 9 | 76.027 | 32.777 | 1.788309 / 47.39 | element 5 |
| 10 | -102.083 | 4.208 | 1.805182 / 25.43 | element 6 |
| 11 | 231.409 | 5.99 | air |  |
| 12 | infinity | 56.891 | 1.805182 / 25.43 | filter or cover plate |
| 13 | infinity | 0.737 | air |  |
| 14 | 79.992 | 5.775 | 1.62049 / 36.24 | element 7 |
| 15 | 53.64 | 8.885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table of example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a barrel distortion of 25.6 percent for the edge of the field, on purpose: the
  lens works with a tube or eyepiece that distorts the other way. The traced image height fits to
  it.
- The claims print the same table again. It agrees in every digit.
- The table was read by an AI from the text of the patent and traced before it was taken.

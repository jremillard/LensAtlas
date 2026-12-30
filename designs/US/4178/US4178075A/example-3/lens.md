# Objective for an image intensifier tube, with barrel distortion, 9 elements, 100 mm, f/1.42

- lens: US4178075A/example-3
- source: US4178075A
- example: Example 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.42
- half_field_deg: 25.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast objective for the flat input face of an image intensifier tube (night vision). One positive
element in front, then an angled prism that bends the light path (drawn as a plate) and a filter;
two separate elements in the middle, a singlet and a doublet behind. A negative element in front of
the image flattens the field. 9 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.56 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.656 | 8.738 | 1.788309 / 47.39 | element 1 |
| 2 | 237.497 | 3.28 | air |  |
| 3 | infinity | 67.327 | 1.805182 / 25.43 | element 2 |
| 4 | infinity | 4.318 | air |  |
| 5 | infinity | 2.927 | 1.516800 / 64.17 | filter |
| 6 | infinity | 4.463 | air | stop |
| 7 | -106.926 | 3.615 | 1.805182 / 25.43 | element 4 |
| 8 | 138.238 | 8.599 | air |  |
| 9 | infinity | 7.201 | 1.689002 / 49.48 | element 5 |
| 10 | -103.696 | 0.366 | air |  |
| 11 | 67.01 | 10.787 | 1.620411 / 60.33 | element 6 |
| 12 | 304.786 | 19.398 | air |  |
| 13 | 64.84 | 28.629 | 1.620411 / 60.33 | element 7 |
| 14 | -64.84 | 3.659 | 1.647689 / 33.85 | element 8 |
| 15 | 199.056 | 17.247 | air |  |
| 16 | -99.945 | 2.883 | 1.698951 / 30.07 | element 9 |
| 17 | 195.763 | 4.806 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table of example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a barrel distortion of 21.7 percent for the edge of the field, on purpose: the
  lens works with a tube or eyepiece that distorts the other way. The traced image height fits to
  it.
- The claims print the same table again. It agrees in every digit.
- The patent prints the last thickness for an object at a distance of 32465 mm. The lens is given
  here for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.

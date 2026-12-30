# Photographic lens, 5 elements, 1 mm, f/1.92

- lens: US4407568A/example-4
- source: US4407568A
- example: Example 4 in text.md
- type: photographic lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.92
- half_field_deg: 27.45
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Canon Kabushiki Kaisha from the patent "Large aperture objective with behind
the lens diaphragm". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/1.92, with a half field of 27.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6186 | 0.095 | 1.72 / 50.2 | element 1 |
| 2 | 1.6639 | 0.002 | air |  |
| 3 | 0.3414 | 0.113 | 1.65844 / 50.9 | element 2 |
| 4 | 0.8358 | 0.017 | air |  |
| 5 | 1.597 | 0.024 | 1.7552 / 27.5 | element 3 |
| 6 | 0.2685 | 0.131 | air |  |
| 7 | -0.4132 | 0.037 | 1.72342 / 38 | element 4 |
| 8 | -0.6058 | 0.00239 | air |  |
| 9 | 2.7705 | 0.07 | 1.7859 / 44.2 | element 5 |
| 10 | -0.6449 | 0.6572563 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the thickness of surface 9 is 0.07, the patent
  text has 0.007. With it the printed focal length and the printed total length of 1.1488 follow.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not in the
  text.
- The Abbe number of the third lens is damaged in the text ("2"). 27.5 belongs to its index of
  1.7552.
- The table was read by an AI from the text of the patent and traced before it was taken.

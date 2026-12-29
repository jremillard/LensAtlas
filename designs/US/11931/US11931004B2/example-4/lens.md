# Wide-angle lens, 4 elements, 0.43 mm

- lens: US11931004B2/example-4
- source: US11931004B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.43
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 4
elements with spherical surfaces only. The focal length is 0.43 mm, with a half field of 52.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.0042.
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.561 / 35.4683 | element 1 |
| 2 | 0.5 | 1 | 1.58913 / 61.13 | element 2 |
| 3 | -0.5 | 0 | air |  |
| 4 | infinity | 0 | air |  |
| 5 | 0.5 | 1 | 1.58913 / 61.13 | element 3 |
| 6 | -0.5 | 0.1 | 1.561 / 35.4683 | element 4 |
| 7 | infinity | 1000 | air |  |
| 8 | infinity | -1000 | air | stop |
| 9 | infinity | -0.2635 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.43 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.5 deg | 0.3025 | mm | 0.00605 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop, object distance.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Aperture: the patent prints a numerical aperture of 0.1 at the image and a magnification of
  -0.042.

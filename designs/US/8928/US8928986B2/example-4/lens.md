# Wide-angle microscope eyepiece, 10 mm, half field 41 degrees

- lens: US8928986B2/example-4
- source: US8928986B2
- example: Example 4, in text.md
- type: eyepiece
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle eyepiece by Nikon for a microscope. The picture of the objective lies inside it, behind
the second lens group.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order from the eye to the objective, so the order of the patent is turned
  round. The stop is the pupil of the eye.

## System

- Object at infinity.
- Stop: 6.9 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 41 degrees.
- Image plane: the paraxial focus. It lies in front of the last surface, because the last lens group
  is negative.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.4 | 0.83 | 1.761820 / 26.517 | element 1 |
| 2 | -133.6 | 3.13 | 1.729160 / 54.660 | element 2 |
| 3 | -11.23 | 0.16 | air |  |
| 4 | 133.4 | 2.68 | 1.729160 / 54.660 | element 3 |
| 5 | -25.2 | 0.16 | air |  |
| 6 | 17.8 | 5.34 | 1.729160 / 54.660 | element 4 |
| 7 | -23.8 | 0.83 | 1.805180 / 25.432 | element 5 |
| 8 | 117 | 9.63 | air |  |
| 9 | 10.2 | 2.67 | 1.755000 / 52.285 | element 6 |
| 10 | 11.1 | 2.54 | air |  |
| 11 | 109.7 | 0.63 | 1.497000 / 81.609 | element 7 |
| 12 | 10.2 | 1.55 | 1.805180 / 25.432 | element 8 |
| 13 | 21.1 | 3.34 | air |  |
| 14 | -7.2 | 1.84 | 1.755200 / 27.512 | element 9 |
| 15 | -13.37 | 2.7 | 1.755000 / 52.285 | element 10 |
| 16 | -10.77 | -15.0485 | air | to the image, which lies in front of this surface |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

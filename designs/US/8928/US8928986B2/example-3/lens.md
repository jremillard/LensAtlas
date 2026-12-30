# Wide-angle microscope eyepiece, 10 mm, half field 41 degrees

- lens: US8928986B2/example-3
- source: US8928986B2
- example: Example 3, in text.md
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
- Stop: 5.9 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 41 degrees.
- Image plane: the paraxial focus. It lies in front of the last surface, because the last lens group
  is negative.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.53 | 0.8 | 1.761820 / 26.517 | element 1 |
| 2 | -50.4 | 2.7 | 1.729160 / 54.660 | element 2 |
| 3 | -11.2 | 0.14 | air |  |
| 4 | 145.1 | 3 | 1.729160 / 54.660 | element 3 |
| 5 | -19.7 | 0.17 | air |  |
| 6 | 20.2 | 5.4 | 1.729160 / 54.660 | element 4 |
| 7 | -20.2 | 0.83 | 1.805180 / 25.432 | element 5 |
| 8 | 80.68 | 9.8 | air |  |
| 9 | 9.2 | 3.3 | 1.729160 / 54.660 | element 6 |
| 10 | 8.4 | 4 | air |  |
| 11 | 84.7 | 0.67 | 1.516800 / 64.103 | element 7 |
| 12 | 11.4 | 1.88 | 1.805180 / 25.432 | element 8 |
| 13 | 50.4 | 3.3 | air |  |
| 14 | -7.73 | 0.84 | 1.755200 / 27.512 | element 9 |
| 15 | -18.5 | 3.7 | 1.804200 / 46.486 | element 10 |
| 16 | -11.77 | -18.8073 | air | to the image, which lies in front of this surface |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 2 of the patent (here surface 15) is printed as -18.500. It is read as
  +18.500: with this sign the focal length is 10.00 and that of the first lens pair is -6.72 times
  10, both as printed. With the printed sign they are 10.68 and -9.9.
- The table was read by an AI from the text of the patent and traced before it was taken.

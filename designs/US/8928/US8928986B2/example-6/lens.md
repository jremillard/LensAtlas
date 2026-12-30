# Wide-angle microscope eyepiece with additional lens, 8.43 mm, half field 41 degrees

- lens: US8928986B2/example-6
- source: US8928986B2
- example: Example 6, in text.md
- type: eyepiece
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.43
- f_number: not given
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle eyepiece by Nikon for a microscope. The picture of the objective lies inside it, behind
the second lens group. Two more lenses in front of the eyepiece of example 1 (here at the end) make
it stronger.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order from the eye to the objective, so the order of the patent is turned
  round. The stop is the pupil of the eye.

## System

- Object at infinity.
- Stop: 6 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 41 degrees.
- Image plane: the paraxial focus. It lies in front of the last surface, because the last lens group
  is negative.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.56 | 0.9 | 1.761820 / 26.517 | element 1 |
| 2 | -33.6 | 2.7 | 1.729160 / 54.660 | element 2 |
| 3 | -9.5 | 0.18 | air |  |
| 4 | 89.1 | 3 | 1.729160 / 54.660 | element 3 |
| 5 | -23.2 | 0.17 | air |  |
| 6 | 19.4 | 5.4 | 1.729160 / 54.660 | element 4 |
| 7 | -24.54 | 0.84 | 1.805180 / 25.432 | element 5 |
| 8 | 114.3 | 10.05 | air |  |
| 9 | 9.5 | 3.4 | 1.772500 / 49.615 | element 6 |
| 10 | 8.1 | 4 | air |  |
| 11 | 80.7 | 0.65 | 1.516800 / 64.103 | element 7 |
| 12 | 10.6 | 1.9 | 1.805180 / 25.432 | element 8 |
| 13 | 31 | 3.3 | air |  |
| 14 | -7.6 | 0.85 | 1.723420 / 37.935 | element 9 |
| 15 | 168.1 | 3.7 | 1.772500 / 49.615 | element 10 |
| 16 | -11.2 | 0.5 | air |  |
| 17 | 16 | 2.5 | 1.568830 / 55.987 | element 11 |
| 18 | -203.2 | 1.3 | air |  |
| 19 | -32 | 0.77 | 1.516800 / 63.881 | element 12 |
| 20 | 17.52 | -17.3537 | air | to the image, which lies in front of this surface |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.43 | mm | 0.0337 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

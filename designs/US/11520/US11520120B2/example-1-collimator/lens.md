# Collimator lens, 4 elements, 78.39 mm

- lens: US11520120B2/example-1-collimator
- source: US11520120B2
- example: Example 1, optical system 100, in text.md
- type: collimator lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.39
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A collimator lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus
and accessory apparatus including the same". It has 4 elements with spherical surfaces only. The
focal length is 78.39 mm. It turns the light of an intermediate image into parallel light. Behind it
a row of small camera lenses with different color filters takes several pictures at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9 from surface 1.
- Stop: surface 9.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.89 | 10 | 1.658 / 57.3 | element 1 |
| 2 | -28.68 | 3.46 | air |  |
| 3 | -149.23 | 2 | 1.516 / 64.1 | element 2 |
| 4 | 15.32 | 35.64 | air |  |
| 5 | -421.03 | 3 | 1.755 / 27.5 | element 3 |
| 6 | 50.51 | 1.89 | air |  |
| 7 | 68.89 | 9 | 1.62 / 60.3 | element 4 |
| 8 | -28.53 | 0.15 | air |  |
| 9 | infinity |  | air | to the image, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.39 | mm | 0.47 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent begins with the plane of the intermediate image. Here it is the object, 9
  mm in front of surface 1.
- Real rays from the middle of the object, up to 0.1 radian from the axis, leave the lens parallel
  to the axis within 0.0048 degrees.
- The indices are printed with three decimals. That explains differences of the focal length up to
  half a percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

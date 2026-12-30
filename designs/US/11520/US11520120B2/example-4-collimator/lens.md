# Collimator lens, 4 elements, 109.6 mm

- lens: US11520120B2/example-4-collimator
- source: US11520120B2
- example: Example 4, optical system 100, in text.md
- type: collimator lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 109.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A collimator lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus
and accessory apparatus including the same". It has 4 elements with spherical surfaces only. The
focal length is 109.6 mm. It turns the light of an intermediate image into parallel light. Behind it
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
| 1 | 56.56 | 10 | 1.581 / 40.7 | element 1 |
| 2 | -28.95 | 8.33 | air |  |
| 3 | -49.18 | 2 | 1.62 / 60.3 | element 2 |
| 4 | 14.05 | 36.57 | air |  |
| 5 | -584.61 | 3 | 1.755 / 27.5 | element 3 |
| 6 | 48.17 | 1.94 | air |  |
| 7 | 65.96 | 9 | 1.62 / 60.3 | element 4 |
| 8 | -28.24 | 0.15 | air |  |
| 9 | infinity |  | air | to the image, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 109.6 | mm | 0.66 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent begins with the plane of the intermediate image. Here it is the object, 9
  mm in front of surface 1.
- Real rays from the middle of the object, up to 0.1 radian from the axis, leave the lens parallel
  to the axis within 0.022 degrees.
- The indices are printed with three decimals. That explains differences of the focal length up to
  half a percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

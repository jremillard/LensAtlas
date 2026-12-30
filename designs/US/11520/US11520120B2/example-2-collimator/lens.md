# Collimator lens, 5 elements, 166.69 mm

- lens: US11520120B2/example-2-collimator
- source: US11520120B2
- example: Example 2, optical system 100, in text.md
- type: collimator lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 166.69
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A collimator lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus
and accessory apparatus including the same". It has 5 elements with spherical surfaces only. The
focal length is 166.69 mm. It turns the light of an intermediate image into parallel light. Behind
it a row of small camera lenses with different color filters takes several pictures at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 10.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.3 | 12 | 1.74 / 28.3 | element 1 |
| 2 | -1780.11 | 17 | air |  |
| 3 | -26.3 | 2 | 1.589 / 61.1 | element 2 |
| 4 | 10.91 | 28.45 | air |  |
| 5 | -22.49 | 1 | 1.738 / 32.3 | element 3 |
| 6 | infinity | 8 | 1.487 / 70.2 | element 4 |
| 7 | -20.08 | 0.15 | air |  |
| 8 | -341.44 | 7 | 1.62 / 60.3 | element 5 |
| 9 | -31.91 | 0.15 | air |  |
| 10 | infinity |  | air | to the image, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 166.69 | mm | 1 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent begins with the plane of the intermediate image. Here it is the object, 5
  mm in front of surface 1.
- Real rays from the middle of the object, up to 0.1 radian from the axis, leave the lens parallel
  to the axis within 0.076 degrees.
- The indices are printed with three decimals. That explains differences of the focal length up to
  half a percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Collimator lens, 5 elements, 54.83 mm

- lens: US11520120B2/example-3-collimator
- source: US11520120B2
- example: Example 3, optical system 100, in text.md
- type: collimator lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.83
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A collimator lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus
and accessory apparatus including the same". It has 5 elements with spherical surfaces only. The
focal length is 54.83 mm. It turns the light of an intermediate image into parallel light. Behind it
a row of small camera lenses with different color filters takes several pictures at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 10.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.32 | 8 | 1.749 / 35.3 | element 1 |
| 2 | -28.74 | 0.15 | air |  |
| 3 | 19.82 | 2 | 1.487 / 70.2 | element 2 |
| 4 | 15.3 | 21.75 | air |  |
| 5 | -15.84 | 2.08 | 1.722 / 29.2 | element 3 |
| 6 | 154.02 | 8 | 1.613 / 58.7 | element 4 |
| 7 | -20.68 | 0.15 | air |  |
| 8 | -162.02 | 7 | 1.744 / 44.8 | element 5 |
| 9 | -33.54 | 0.15 | air |  |
| 10 | infinity |  | air | to the image, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.83 | mm | 0.33 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent begins with the plane of the intermediate image. Here it is the object, 10
  mm in front of surface 1.
- Real rays from the middle of the object, up to 0.1 radian from the axis, leave the lens parallel
  to the axis within 0.012 degrees.
- The indices are printed with three decimals. That explains differences of the focal length up to
  half a percent.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Eyepiece, 5 elements, 10.87 mm

- lens: US5969873A/numerical-example-7
- source: US5969873A
- example: Numerical example 7, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.87
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens with image located in space
between first and second lens units". It has 5 elements with spherical surfaces only. The focal
length is 10.87 mm, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -6.1614 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 10.
- Aperture: 2.8 mm diameter at the stop.
- Half field: 30 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.887 | 1.08 | 1.51742 / 52.4 | element 1 |
| 2 | 39.802 | 1.64 | air |  |
| 3 | -33.532 | 5.09 | 1.834 / 37.2 | element 2 |
| 4 | -10.601 | 12.5 | air |  |
| 5 | -577.539 | 1.35 | 1.80518 / 25.4 | element 3 |
| 6 | 19.33 | 9.43 | 1.62299 / 58.2 | element 4 |
| 7 | -16.915 | 2.7 | air |  |
| 8 | 16.88 | 5.26 | 1.62299 / 58.2 | element 5 |
| 9 | 662.77 | 10.8 | air |  |
| 10 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.87 | mm | 0.0435 | printed | lens table of Lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the observed plane to the eye. The object distance is not printed; it is
  calculated so that the light leaves parallel.
- The table prints the full field as 30 degrees. All other examples with this focal length and pupil
  have 60 degrees, and the text promises 60 degrees, so 30 is taken as the half field.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

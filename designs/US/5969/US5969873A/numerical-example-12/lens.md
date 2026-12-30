# Eyepiece, 4 elements, 10.85 mm

- lens: US5969873A/numerical-example-12
- source: US5969873A
- example: Numerical example 12, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.85
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens with image located in space
between first and second lens units". It has 4 elements with spherical surfaces only. The focal
length is 10.85 mm, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -4.0613 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 8.
- Aperture: 2.8 mm diameter at the stop.
- Half field: 30.0 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.5 | 4 | 1.65844 / 50.9 | element 1 |
| 2 | -8.769 | 10 | air |  |
| 3 | -105.565 | 1.3 | 1.80518 / 25.4 | element 2 |
| 4 | 15.063 | 7.5 | 1.62299 / 58.2 | element 3 |
| 5 | -14.807 | 0.2 | air |  |
| 6 | 12.899 | 5.06 | 1.62299 / 58.2 | element 4 |
| 7 | 216.78 | 10.8 | air |  |
| 8 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.85 | mm | 0.0434 | printed | lens table of Lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the observed plane to the eye. The object distance is not printed; it is
  calculated so that the light leaves parallel.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

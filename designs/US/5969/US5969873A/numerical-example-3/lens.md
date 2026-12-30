# Eyepiece, 6 elements, 25 mm

- lens: US5969873A/numerical-example-3
- source: US5969873A
- example: Numerical example 3, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25
- f_number: not given
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens with image located in space
between first and second lens units". It has 6 elements with spherical surfaces only. The focal
length is 25 mm, with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.8925 from surface 1.
- Stop: surface 12.
- Aperture: 5 mm diameter at the stop.
- Half field: 27.5 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -133.79 | 3.74 | 1.834 / 37.2 | element 1 |
| 2 | -36 | 9.5 | air |  |
| 3 | -15.36 | 1.8 | 1.64769 / 33.8 | element 2 |
| 4 | -710.79 | 0.63 | air |  |
| 5 | -138.23 | 7.51 | 1.7725 / 49.6 | element 3 |
| 6 | -20.83 | 0.2 | air |  |
| 7 | 45.44 | 4.55 | 1.7725 / 49.6 | element 4 |
| 8 | -295.68 | 0.2 | air |  |
| 9 | 18.13 | 1.5 | 1.84666 / 23.8 | element 5 |
| 10 | 10.8 | 5.4 | 1.713 / 53.8 | element 6 |
| 11 | 18.92 | 15 | air |  |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the observed plane to the eye. The object distance is not printed; it is
  calculated so that the light leaves parallel.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

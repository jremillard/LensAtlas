# Eyepiece, 7 elements, 25 mm

- lens: US5255121A/example-1
- source: US5255121A
- example: Example 1
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Ultra-wide field eyepiece for
microscopes". It has 7 elements with spherical surfaces only. The focal length is 25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.2143 | 3 | 1.7552 / 27.51 | element 1 |
| 2 | 38.1555 | 4.5 | air |  |
| 3 | -675.2436 | 4.5 | 1.7552 / 27.51 | element 2 |
| 4 | -51.9734 | 8.001 | air |  |
| 5 | infinity | 14.4967 | air |  |
| 6 | -68.3048 | 3.5 | 1.7552 / 27.51 | element 3 |
| 7 | 92.832 | 3.8 | air |  |
| 8 | 258.591 | 6.7 | 1.60311 / 60.7 | element 4 |
| 9 | -34.6242 | 0.2 | air |  |
| 10 | 77.0584 | 5.5 | 1.697 / 48.51 | element 5 |
| 11 | -90.5779 | 0.15 | air |  |
| 12 | 22.9329 | 7.8 | 1.6779 / 55.33 | element 6 |
| 13 | -224.4094 | 2 | 1.84666 / 23.78 | element 7 |
| 14 | 39.6789 | 19.26236 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5, the diameter of the image between the lenses that
  the eyepiece is used for, and the plots are labelled with half of it.

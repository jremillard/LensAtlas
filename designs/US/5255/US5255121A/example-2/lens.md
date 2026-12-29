# Eyepiece, 7 elements, 25 mm

- lens: US5255121A/example-2
- source: US5255121A
- example: Example 2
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
| 1 | 69.0304 | 6.9 | 1.84666 / 23.78 | element 1 |
| 2 | 36.5646 | 5.9 | air |  |
| 3 | -177.6991 | 6.9 | 1.84666 / 23.78 | element 2 |
| 4 | -50.2481 | 8.001 | air |  |
| 5 | infinity | 14.5 | air |  |
| 6 | -65.5582 | 2.6 | 1.84666 / 23.78 | element 3 |
| 7 | 97.1595 | 4.3 | air |  |
| 8 | 327.7812 | 6.7 | 1.755 / 52.33 | element 4 |
| 9 | -39.7932 | 0.2 | air |  |
| 10 | 76.7099 | 5.5 | 1.816 / 46.62 | element 5 |
| 11 | -129.2774 | 0.15 | air |  |
| 12 | 25.6909 | 7.8 | 1.755 / 52.33 | element 6 |
| 13 | -189.6563 | 2 | 1.84666 / 23.78 | element 7 |
| 14 | 39.6789 | 19.26226 | air | to the paraxial focus |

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

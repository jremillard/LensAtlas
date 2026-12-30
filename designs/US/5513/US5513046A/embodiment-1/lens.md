# Photographic lens, 6 elements, 8.24 mm, f/1.24

- lens: US5513046A/embodiment-1
- source: US5513046A
- example: Embodiment 1 in text.md
- type: photographic lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.24
- f_number: 1.24
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Fuji Photo Optical Co., Ltd. from the patent "Large aperture retrofocus
lens". It has 6 elements with spherical surfaces only. The focal length is 8.24 mm at f/1.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.378 | 2.85 | 1.755 / 44.7 | element 1 |
| 2 | 5594.112 | 0.18 | air |  |
| 3 | 13.877 | 1.71 | 1.49 / 64.9 | element 2 |
| 4 | 5.021 | 5.03 | air |  |
| 5 | -6.338 | 6.22 | 1.713 / 54.3 | element 3 |
| 6 | -10.12 | 6.58 | air |  |
| 7 | 80.292 | 2.5 | 1.80518 / 25.5 | element 4 |
| 8 | 9.806 | 4.81 | 1.71298 / 54.3 | element 5 |
| 9 | -16.935 | 0.15 | air |  |
| 10 | 12.271 | 3.5 | 1.713 / 54.3 | element 6 |
| 11 | 67.431 | 1 | air |  |
| 12 | infinity | 4 | 1.5168 / 64.2 | filter or cover plate |
| 13 | infinity | 6.917932 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focus from surface 11, about 1.28 f with the filter as air, follows too: 10.55
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

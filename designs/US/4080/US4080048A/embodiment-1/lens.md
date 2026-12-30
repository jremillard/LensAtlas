# Ultra-high resolution reducing lens, 1/100, f/1.0, 8 elements

- lens: US4080048A/embodiment-1
- source: US4080048A
- example: Embodiment 1 in text.md
- type: reduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1
- magnification: -0.01
- wavelength_um: 0.5876
- reading: AI

## Description

A reduction lens by Olympus Optical Co., Ltd. from the patent "Ultra-high resolution reducing lens
system". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 97.238 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.351 | 0.265 | 1.56873 / 63.16 | element 1 |
| 2 | -6.734 | 0.096 | air |  |
| 3 | 4.114 | 0.235 | 1.51742 / 52.29 | element 2 |
| 4 | 1.23 | 5.361 | air |  |
| 5 | 3.362 | 0.867 | 1.51633 / 64.15 | element 3 |
| 6 | -2.197 | 0.096 | 1.80518 / 25.43 | element 4 |
| 7 | -3.988 | 0.132 | air |  |
| 8 | 2.493 | 0.389 | 1.56873 / 63.16 | element 5 |
| 9 | 21.991 | 0.015 | air |  |
| 10 | 1.72 | 0.188 | 1.80518 / 25.43 | element 6 |
| 11 | 0.848 | 0.74 | 1.6668 / 33.04 | element 7 |
| 12 | 2.561 | 0.015 | air |  |
| 13 | 1.222 | 0.54 | 1.7552 / 27.51 | element 8 |
| 14 | 0.818 | 0.523015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| m | magnification |  | -0.01 |  | 5e-05 | printed | text.md, heading of the embodiment |
| f_a | focal length of lens group I | surfaces 1 to 4 | -5.731 | mm | 0.02 | printed | text.md, below the table |
| f_b | focal length of lens group II | surfaces 5 to 14 | 1.554 | mm | 0.004 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1.
- The patent prints an image distance of 0.924. The light comes together 0.523 behind the last
  surface; in all four embodiments the printed value is about 0.4 larger, while focal length,
  magnification and object distance agree. The patent does not say from where it is measured
  (perhaps a protective glass was meant). The calculated distance is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

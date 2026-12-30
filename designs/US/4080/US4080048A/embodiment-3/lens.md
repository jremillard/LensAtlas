# Ultra-high resolution reducing lens, 1/100, f/1.0, 9 elements

- lens: US4080048A/embodiment-3
- source: US4080048A
- example: Embodiment 3 in text.md
- type: reduction lens
- elements: 9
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
system". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 97.594 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.016 | 0.286 | 1.72151 / 29.24 | element 1 |
| 2 | -6.132 | 0.066 | air |  |
| 3 | 4.244 | 0.198 | 1.51633 / 64.15 | element 2 |
| 4 | 1.082 | 4.873 | air |  |
| 5 | -3.728 | 0.349 | 1.63854 / 55.38 | element 3 |
| 6 | -1.99 | 0.193 | air |  |
| 7 | 2.203 | 0.848 | 1.51633 / 64.15 | element 4 |
| 8 | -2.151 | 0.078 | 1.80518 / 25.43 | element 5 |
| 9 | 7.315 | 0.102 | air |  |
| 10 | 2.189 | 0.421 | 1.72151 / 29.24 | element 6 |
| 11 | 7.598 | 0.015 | air |  |
| 12 | 1.555 | 0.185 | 1.80518 / 25.43 | element 7 |
| 13 | 0.849 | 0.678 | 1.6668 / 33.04 | element 8 |
| 14 | 2.906 | 0.015 | air |  |
| 15 | 1.353 | 0.43 | 1.7495 / 35.19 | element 9 |
| 16 | 0.905 | 0.5233332 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| m | magnification |  | -0.01 |  | 5e-05 | printed | text.md, heading of the embodiment |
| f_a | focal length of lens group I | surfaces 1 to 4 | -4.861 | mm | 0.02 | printed | text.md, below the table |
| f_b | focal length of lens group II | surfaces 5 to 16 | 1.596 | mm | 0.004 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r8 is printed as 1.151 in the description and -2.151 in the claim, radius r11 as 7.598 and
  8.598. Used: -2.151 and 7.598; only this pair gives the printed focal length of 1 and of the rear
  group (1.595, printed 1.596).
- Lengths are for a focal length of 1.
- The patent prints an image distance of 0.927. The light comes together 0.523 behind the last
  surface; in all four embodiments the printed value is about 0.4 larger, while focal length,
  magnification and object distance agree. The patent does not say from where it is measured
  (perhaps a protective glass was meant). The calculated distance is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

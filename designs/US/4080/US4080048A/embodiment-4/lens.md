# Ultra-high resolution reducing lens, 1/100, f/1.0, 10 elements

- lens: US4080048A/embodiment-4
- source: US4080048A
- example: Embodiment 4 in text.md
- type: reduction lens
- elements: 10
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
system". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 96.646 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.249 | 0.27 | 1.72151 / 29.24 | element 1 |
| 2 | -26.95 | 0.014 | air |  |
| 3 | 1.796 | 0.191 | 1.51633 / 64.15 | element 2 |
| 4 | 1.222 | 0.681 | air |  |
| 5 | 3.288 | 0.219 | 1.51633 / 64.15 | element 3 |
| 6 | 1.205 | 3.935 | air |  |
| 7 | -8.568 | 0.459 | 1.63854 / 55.38 | element 4 |
| 8 | -2.256 | 0.239 | air |  |
| 9 | 5.154 | 0.846 | 1.51633 / 64.15 | element 5 |
| 10 | -1.687 | 0.14 | 1.80518 / 25.43 | element 6 |
| 11 | 66.631 | 0.136 | air |  |
| 12 | 2.022 | 0.414 | 1.72342 / 37.95 | element 7 |
| 13 | -63.263 | 0.016 | air |  |
| 14 | 1.622 | 0.158 | 1.80518 / 25.43 | element 8 |
| 15 | 0.783 | 0.652 | 1.6668 / 33.04 | element 9 |
| 16 | 3.491 | 0.016 | air |  |
| 17 | 1.326 | 0.42 | 1.7495 / 35.19 | element 10 |
| 18 | 0.833 | 0.533359 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| m | magnification |  | -0.01 |  | 5e-05 | printed | text.md, heading of the embodiment |
| f_a | focal length of lens group I | surfaces 1 to 6 | -4.45 | mm | 0.02 | printed | text.md, below the table |
| f_b | focal length of lens group II | surfaces 7 to 18 | 1.499 | mm | 0.004 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1.
- The patent prints an image distance of 0.932. The light comes together 0.533 behind the last
  surface; in all four embodiments the printed value is about 0.4 larger, while focal length,
  magnification and object distance agree. The patent does not say from where it is measured
  (perhaps a protective glass was meant). The calculated distance is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

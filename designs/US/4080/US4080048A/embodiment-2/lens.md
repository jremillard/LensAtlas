# Ultra-high resolution reducing lens, 1/100, f/1.0, 9 elements

- lens: US4080048A/embodiment-2
- source: US4080048A
- example: Embodiment 2 in text.md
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

- Object at a distance of 95.704 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.168 | 0.289 | 1.72 / 50.25 | element 1 |
| 2 | -5.556 | 0.036 | air |  |
| 3 | 1.422 | 0.17 | 1.51742 / 52.29 | element 2 |
| 4 | 1.189 | 0.647 | air |  |
| 5 | 2.686 | 0.215 | 1.51633 / 64.15 | element 3 |
| 6 | 1.48 | 4.94 | air |  |
| 7 | -40.089 | 0.838 | 1.51633 / 64.15 | element 4 |
| 8 | -1.34 | 0.126 | 1.80518 / 25.43 | element 5 |
| 9 | -2.542 | 0.104 | air |  |
| 10 | 2.191 | 0.37 | 1.6516 / 58.67 | element 6 |
| 11 | -13.79 | 0.014 | air |  |
| 12 | 1.503 | 0.156 | 1.80518 / 25.43 | element 7 |
| 13 | 1.201 | 0.605 | 1.6583 / 57.33 | element 8 |
| 14 | 2.731 | 0.014 | air |  |
| 15 | 1.214 | 0.437 | 1.7495 / 35.19 | element 9 |
| 16 | 0.749 | 0.5155532 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| m | magnification |  | -0.01 |  | 5e-05 | printed | text.md, heading of the embodiment |
| f_a | focal length of lens group I | surfaces 1 to 6 | -9.006 | mm | 0.02 | printed | text.md, below the table |
| f_b | focal length of lens group II | surfaces 7 to 16 | 1.326 | mm | 0.004 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r9 is printed as 2.542 in the description and -2.542 in the claim. Used: -2.542, which
  gives the printed focal length and magnification.
- Lengths are for a focal length of 1.
- The patent prints an image distance of 0.910. The light comes together 0.516 behind the last
  surface; in all four embodiments the printed value is about 0.4 larger, while focal length,
  magnification and object distance agree. The patent does not say from where it is measured
  (perhaps a protective glass was meant). The calculated distance is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

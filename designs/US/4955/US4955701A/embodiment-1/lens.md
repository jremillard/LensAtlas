# Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/12.3, magnification 1

- lens: US4955701A/embodiment-1
- source: US4955701A
- example: Embodiment 1 in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 12.3
- half_field_deg: 20.5
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Apochromat optical system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/12.3, with a half field
of 20.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 191.955 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.486 | 1.97 | 1.63854 / 55.4 | element 1 |
| 2 | 45.761 | 0 | air |  |
| 3 | 45.761 | 1.09 | 1.6134 / 43.8 | element 2 |
| 4 | 12.427 | 1.87 | air |  |
| 5 | 20.701 | 1.17 | 1.717 / 47.9 | element 3 |
| 6 | 26.321 | 4.72 | air |  |
| 7 | -26.321 | 1.17 | 1.717 / 47.9 | element 4 |
| 8 | -20.701 | 1.87 | air |  |
| 9 | -12.427 | 1.09 | 1.6134 / 43.8 | element 5 |
| 10 | -45.761 | 0 | air |  |
| 11 | -45.761 | 1.97 | 1.63854 / 55.4 | element 6 |
| 12 | -14.486 | 191.9548 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 7 to 9 in text.md. Glasses: SK18, KzFS4, LaF3.
- The patent prints the magnification, but not the object distance. It was calculated from the
  magnification.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

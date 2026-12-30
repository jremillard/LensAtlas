# Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/7.5, magnification 1

- lens: US4955701A/embodiment-4
- source: US4955701A
- example: Embodiment 4 in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 7.5
- half_field_deg: 20
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Apochromat optical system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/7.5, with a half field
of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 186.612 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.998 | 4.45 | 1.7 / 48.1 | element 1 |
| 2 | -124.758 | 0.27 | air |  |
| 3 | -116.169 | 1.6 | 1.65412 / 39.7 | element 2 |
| 4 | 18.67 | 0.77 | air |  |
| 5 | 26.639 | 2.74 | 1.72 / 46 | element 3 |
| 6 | 38.117 | 8.4 | air |  |
| 7 | -38.117 | 2.74 | 1.72 / 46 | element 4 |
| 8 | -26.639 | 0.77 | air |  |
| 9 | -18.67 | 1.6 | 1.65412 / 39.7 | element 5 |
| 10 | 116.169 | 0.27 | air |  |
| 11 | 124.758 | 4.45 | 1.7 / 48.1 | element 6 |
| 12 | -23.998 | 186.613 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 16 to 18 in text.md. Glasses: LaF01, KzFS5, LaF011.
- The patent prints the magnification, but not the object distance. It was calculated from the
  magnification.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

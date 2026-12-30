# Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/9, magnification 1

- lens: US4955701A/embodiment-5
- source: US4955701A
- example: Embodiment 5 in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 9
- half_field_deg: 21.6
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Apochromat optical system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/9, with a half field of
21.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 185.746 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.6 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.84 | 4.46 | 1.717 / 47.9 | element 1 |
| 2 | -133.188 | 0.39 | air |  |
| 3 | -111.538 | 0.6 | 1.65412 / 39.7 | element 2 |
| 4 | 18.51 | 0.496708 | air |  |
| 5 | 25.228 | 1.57 | 1.744 / 44.8 | element 3 |
| 6 | 35.194 | 12.92 | air |  |
| 7 | -35.194 | 1.57 | 1.744 / 44.8 | element 4 |
| 8 | -25.228 | 0.496708 | air |  |
| 9 | -18.51 | 0.6 | 1.65412 / 39.7 | element 5 |
| 10 | 111.538 | 0.39 | air |  |
| 11 | 133.188 | 4.46 | 1.717 / 47.9 | element 6 |
| 12 | -23.84 | 185.7459 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 19 to 21 in text.md. Glasses: LaF3, KzFS5, LaF2.
- The patent prints the magnification, but not the object distance. It was calculated from the
  magnification.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

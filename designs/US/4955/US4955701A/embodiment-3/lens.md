# Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/8, magnification 1

- lens: US4955701A/embodiment-3
- source: US4955701A
- example: Embodiment 3 in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 20.2
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Apochromat optical system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/8, with a half field of
20.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 178.393 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.2 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.105 | 4.66 | 1.8044 / 39.6 | element 1 |
| 2 | -81.831 | 0.18 | air |  |
| 3 | -76.521 | 1.5 | 1.72047 / 34.7 | element 2 |
| 4 | 20.33 | 0.27 | air |  |
| 5 | 22.234 | 2.64 | 1.863 / 41.5 | element 3 |
| 6 | 37.249 | 22.2 | air |  |
| 7 | -37.249 | 2.64 | 1.863 / 41.5 | element 4 |
| 8 | -22.234 | 0.27 | air |  |
| 9 | -20.33 | 1.5 | 1.72047 / 34.7 | element 5 |
| 10 | 76.521 | 0.18 | air |  |
| 11 | 81.831 | 4.66 | 1.8044 / 39.6 | element 6 |
| 12 | -35.105 | 178.3923 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 13 to 15 in text.md. Glasses: LaSF013, KzFS8, LaSF07.
- The patent prints the magnification, but not the object distance. It was calculated from the
  magnification.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

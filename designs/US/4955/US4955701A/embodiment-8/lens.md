# Color-corrected copying lens (apochromat), 6 elements, 100.01 mm, f/7.6, magnification 1

- lens: US4955701A/embodiment-8
- source: US4955701A
- example: Embodiment 8 in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.01
- f_number: 7.6
- half_field_deg: 20.6
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Apochromat optical system". It
has 6 elements with spherical surfaces only. The focal length is 100.01 mm at f/7.6, with a half
field of 20.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 185.485 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.6 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.362 | 6.5 | 1.6779 / 50.7 | element 1 |
| 2 | -63.984 | 0.22 | air |  |
| 3 | -61.932 | 1.73 | 1.6134 / 43.8 | element 2 |
| 4 | 18.206 | 0.13 | air |  |
| 5 | 19.769 | 2.36 | 1.6935 / 50.8 | element 3 |
| 6 | 34.59 | 6.9 | air |  |
| 7 | -35.243 | 2.36 | 1.717 / 47.9 | element 4 |
| 8 | -23.313 | 0.13 | air |  |
| 9 | -19.627 | 1.73 | 1.6134 / 43.8 | element 5 |
| 10 | 49.149 | 0.22 | air |  |
| 11 | 52.678 | 6.5 | 1.6779 / 53.3 | element 6 |
| 12 | -28.893 | 189.0889 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.01 | mm | 0.4 | printed | Embodiment 8 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 26 to 28 in text.md. Glasses: as named there.
- The patent prints the magnification, but not the object distance. It was calculated from the
  magnification.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

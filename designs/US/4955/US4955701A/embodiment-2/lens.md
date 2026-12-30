# Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/8, magnification 1

- lens: US4955701A/embodiment-2
- source: US4955701A
- example: Embodiment 2 in text.md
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

- Object at a distance of 177.23 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.2 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.586 | 6.49 | 1.834 / 37.2 | element 1 |
| 2 | -128.009 | 0.85 | air |  |
| 3 | -111.742 | 1.32 | 1.72047 / 34.7 | element 2 |
| 4 | 17.92 | 0.15 | air |  |
| 5 | 18.686 | 3.25 | 1.863 / 41.5 | element 3 |
| 6 | 53.84 | 21.72 | air |  |
| 7 | -53.84 | 3.25 | 1.863 / 41.5 | element 4 |
| 8 | -18.686 | 0.15 | air |  |
| 9 | -17.92 | 1.32 | 1.72047 / 34.7 | element 5 |
| 10 | 111.742 | 0.85 | air |  |
| 11 | 128.009 | 6.49 | 1.834 / 37.2 | element 6 |
| 12 | -57.586 | 177.2301 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 10 to 12 in text.md. Glasses: LaSF010, KzFS8, LaSF07.
- The patent prints the magnification, but not the object distance. It was calculated from the
  magnification.
- The F-number is that for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

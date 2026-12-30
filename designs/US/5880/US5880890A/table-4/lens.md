# Focus detector lens, 6 elements, 107.51 mm, f/6.4

- lens: US5880890A/table-4
- source: US5880890A
- example: Table 4 in text.md
- type: focus detector lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 107.51
- f_number: 6.4
- wavelength_um: 0.5461
- reading: AI

## Description

A focus detector lens by Nikon Corporation from the patent "Optical system having a focal point
detection device". It has 6 elements with spherical surfaces only. The focal length is 107.51 mm at
f/6.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 26.4 | 1.747931 | element 1 |
| 2 | infinity | 10 | air |  |
| 3 | -48.8039 | 3 | 1.518723 | element 2 |
| 4 | -27.0314 | 0.1 | air |  |
| 5 | 37.7332 | 4.5 | 1.518723 | element 3 |
| 6 | -25.2732 | 1.5 | 1.809452 | element 4 |
| 7 | 278.7986 | 1 | air |  |
| 8 | infinity | 1 | 1.539 | element 5 |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 2 | 1.518723 | element 6 |
| 11 | infinity | 98.31254 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.51 | mm | 0.43 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the small lens group behind a beam splitter in a television zoom lens. It forms a second
  image for the focus detector. Surfaces 1 and 2 are the beam splitter.
- The patent prints a partial dispersion ratio (n_d - 1)/(n_g - n_d) for each glass instead of the
  Abbe number: 35.65 for surface 1, 52.19 for surface 3, 52.19 for surface 5, 26.1 for surface 6,
  53.8 for surface 8, 52.19 for surface 10.
- The table was read by an AI from the text of the patent and traced before it was taken.

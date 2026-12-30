# Focus detector lens, 5 elements, 51.36 mm, f/6.4

- lens: US5880890A/table-2
- source: US5880890A
- example: Table 2 in text.md
- type: focus detector lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.36
- f_number: 6.4
- wavelength_um: 0.5461
- reading: AI

## Description

A focus detector lens by Nikon Corporation from the patent "Optical system having a focal point
detection device". It has 5 elements with spherical surfaces only. The focal length is 51.36 mm at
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
| 1 | infinity | 21.7 | 1.747931 | element 1 |
| 2 | infinity | 13 | air |  |
| 3 | 66.488 | 3.2 | 1.518723 | element 2 |
| 4 | -14.2826 | 1.5 | 1.812674 | element 3 |
| 5 | -25.3116 | 1 | air |  |
| 6 | infinity | 1 | 1.539 | element 4 |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 2 | 1.518723 | element 5 |
| 9 | infinity | 48.08266 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.36 | mm | 0.205 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the small lens group behind a beam splitter in a television zoom lens. It forms a second
  image for the focus detector. Surfaces 1 and 2 are the beam splitter.
- The patent prints a partial dispersion ratio (n_d - 1)/(n_g - n_d) for each glass instead of the
  Abbe number: 35.65 for surface 1, 52.19 for surface 3, 19.14 for surface 4, 53.8 for surface 6,
  52.19 for surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.

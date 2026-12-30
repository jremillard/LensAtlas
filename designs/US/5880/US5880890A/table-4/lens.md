# Focus sensor lens of a television zoom, 107.51 mm, f/6.4

- lens: US5880890A/table-4
- source: US5880890A
- example: Table 4 in text.md
- type: focus detection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 107.51
- f_number: 6.4
- wavelength_um: 0.5461
- reading: AI

## Description

The lens that takes light out of a television zoom lens, behind its beam splitter, and forms the
picture for the focus sensor. By Nikon. The light comes from the front part of the zoom and is
nearly parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 26.4 | 1.747931 | beam splitter |
| 2 | infinity | 10 | air |  |
| 3 | -48.8039 | 3 | 1.518723 | element 1 |
| 4 | -27.0314 | 0.1 | air |  |
| 5 | 37.7332 | 4.5 | 1.518723 | element 2 |
| 6 | -25.2732 | 1.5 | 1.809452 | element 3 |
| 7 | 278.7986 | 1 | air |  |
| 8 | infinity | 1 | 1.539 |  |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 2 | 1.518723 |  |
| 11 | infinity | 98.31254 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.51 | mm | 0.43 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is the glass of the beam splitter; the two plates in front of the picture belong
  to the sensor.
- The patent prints a partial dispersion ratio (nd - 1) / (ng - nd) in place of the Abbe number; it
  is left out here.
- The zoom lens itself (tables 1 and 3) is not in LensAtlas: its table gives focal lengths of 8.8 to
  126 mm in place of 5.5 to 49.5.
- The table was read by an AI from the text of the patent and traced before it was taken.

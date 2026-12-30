# Camera lens, 4 elements, 1 mm, f/1.9

- lens: US4545652A/appendix-1d
- source: US4545652A
- example: Appendix 1D, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 13
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens from the patent "Flat field lenses". It has 4 elements with spherical surfaces only.
The focal length is 1 mm at f/1.9, with a half field of 13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8792 | 0.1 | 1.5187 / 64 | element 1 |
| 2 | -1.8792 | 0.005 | air |  |
| 3 | 0.424 | 0.2719 | 1.6152 / 58.4 | element 2 |
| 4 | 0.7659 | 0.04 | air |  |
| 5 | -1.3207 | 0.03 | 1.7231 / 29.3 | element 3 |
| 6 | 0.3253 | 0.06 | air |  |
| 7 | infinity | 0.1098 | air | stop |
| 8 | 1.0864 | 0.11 | 1.694 / 54.5 | element 4 |
| 9 | -0.5267 | 0.579586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Appendix 1D in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5793 | mm | 0.006 | printed | lens table of Appendix 1D in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints this lens as prior art: Sonnar.
- Index: the patent does not say for which light it is. All 4 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.5187 is the glass with 1.51680 at the d
  line.

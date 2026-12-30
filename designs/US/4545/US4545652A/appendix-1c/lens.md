# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4545652A/appendix-1c
- source: US4545652A
- example: Appendix 1C, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens from the patent "Flat field lenses". It has 5 elements with spherical surfaces only.
The focal length is 1 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5546 | 0.07 | 1.5203 / 58.7 | element 1 |
| 2 | 0.4066 | 0.3966 | air |  |
| 3 | 0.6884 | 0.3717 | 1.7162 / 53.6 | element 2 |
| 4 | -1.116 | 0.0619 | air |  |
| 5 | infinity | 0.11 | air | stop |
| 6 | -0.4995 | 0.036 | 1.7231 / 29.3 | element 3 |
| 7 | 1.3178 | 0.036 | air |  |
| 8 | -1.3877 | 0.07 | 1.7468 / 47.9 | element 4 |
| 9 | -0.4716 | 0.003 | air |  |
| 10 | 3.247 | 0.07 | 1.6229 / 60.1 | element 5 |
| 11 | -1.8467 | 1.084383 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Appendix 1C in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.0844 | mm | 0.006 | printed | lens table of Appendix 1C in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints this lens as prior art: Nikon Retrofocus.
- Index: the patent does not say for which light it is. 4 of the 5 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.5203 is the glass with 1.51823 at
  the d line.

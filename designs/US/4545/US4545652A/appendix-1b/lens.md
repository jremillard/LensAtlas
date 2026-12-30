# Wide-angle lens, 4 elements, 1 mm, f/6.3

- lens: US4545652A/appendix-1b
- source: US4545652A
- example: Appendix 1B, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.3
- half_field_deg: 50
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens from the patent "Flat field lenses". It has 4 elements with spherical surfaces
only. The focal length is 1 mm at f/6.3, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1707 | 0.0674 | 1.6229 / 60.1 | element 1 |
| 2 | 0.2511 | 0.0003 | air |  |
| 3 | 0.138 | 0.0076 | 1.7231 / 29.3 | element 2 |
| 4 | 0.1115 | 0.0985 | air |  |
| 5 | infinity | 0.0985 | air | stop |
| 6 | -0.1115 | 0.0076 | 1.7231 / 29.3 | element 3 |
| 7 | -0.138 | 0.0003 | air |  |
| 8 | -0.2511 | 0.0674 | 1.6229 / 60.1 | element 4 |
| 9 | -0.1707 | 0.787752 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Appendix 1B in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.786 | mm | 0.006 | printed | lens table of Appendix 1B in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints this lens as prior art: Richter Topogon.
- Index: the patent does not say for which light it is. Both glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.6229 is the glass with 1.62041 at the d
  line.

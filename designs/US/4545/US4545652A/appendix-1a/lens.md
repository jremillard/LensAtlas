# Wide-angle lens, 2 elements, 1 mm, f/32

- lens: US4545652A/appendix-1a
- source: US4545652A
- example: Appendix 1A, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 32
- half_field_deg: 65
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens from the patent "Flat field lenses". It has 2 elements with spherical surfaces
only. The focal length is 1 mm at f/32, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.0846 | 0.022 | 1.5201 / 64.9 | element 1 |
| 2 | 0.085 | 0.0679 | air |  |
| 3 | infinity | 0.0679 | air | stop |
| 4 | -0.085 | 0.022 | 1.5201 / 64.9 | element 2 |
| 5 | -0.0846 | 0.898617 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Appendix 1A in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8986 | mm | 0.006 | printed | lens table of Appendix 1A in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints this lens as prior art: Goerz Hypergon.
- Index: the patent does not say for which light it is. The only glass is in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.5201 is the glass with 1.51821 at the d
  line.

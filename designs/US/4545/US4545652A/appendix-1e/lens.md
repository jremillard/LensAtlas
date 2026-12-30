# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US4545652A/appendix-1e
- source: US4545652A
- example: Appendix 1E, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 23.5
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens from the patent "Flat field lenses". It has 7 elements with spherical surfaces only.
The focal length is 1 mm at f/1.4, with a half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.889 | 0.1018 | 1.7206 / 47.7 | element 1 |
| 2 | 5.7732 | 0.0012 | air |  |
| 3 | 0.4361 | 0.0971 | 1.7927 / 47.2 | element 2 |
| 4 | 0.6812 | 0.0318 | air |  |
| 5 | 0.9417 | 0.0237 | 1.6942 / 31 | element 3 |
| 6 | 0.3065 | 0.14 | air |  |
| 7 | infinity | 0.1455 | air | stop |
| 8 | -0.3464 | 0.023 | 1.7343 / 28.5 | element 4 |
| 9 | 7.4804 | 0.103 | 1.7923 / 47.2 | element 5 |
| 10 | -0.6071 | 0.0057 | air |  |
| 11 | -1.7485 | 0.0877 | 1.7923 / 47.2 | element 6 |
| 12 | -0.565 | 0.0026 | air |  |
| 13 | 3.2936 | 0.0567 | 1.7479 / 44.5 | element 7 |
| 14 | -2.6223 | 0.709376 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Appendix 1E in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7098 | mm | 0.006 | printed | lens table of Appendix 1E in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints this lens as prior art: Zeiss Double Gauss.
- Index: the patent does not say for which light it is. 5 of the 6 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.6942 is the glass with 1.68893 at
  the d line.

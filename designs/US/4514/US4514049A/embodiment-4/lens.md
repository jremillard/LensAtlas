# Zoom lens for a copying machine, 6 elements, 322.49 to 342.08 mm, f/11.2

- lens: US4514049A/embodiment-4
- source: US4514049A
- example: Fourth embodiment, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 322.49 to 342.08
- f_number: 11.2
- half_field_deg: 14.8 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical for a copying machine, for copies from 0.615 to 1.414 times the
size of the original. 6 elements, all surfaces spherical. The rear half mirrors the front half.
Elements 3 and 4 move inside the lens, and the whole lens moves between original and copy.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | magnification | F-number | half field (deg) | d4 | d6 | d7 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 331.93 | 508.4637 | -1.414 | 11.2 | 14.8 | 8.437 | 8.863 | 8.863 | 8.437 | 743.0692 |
| 2 | 342.08 | 625.7714 | -1 | 11.2 | 17.2 | 6.92 | 10.38 | 10.38 | 6.92 | 625.7714 |
| 3 | 338.87 | 691.7837 | -0.824 | 11.2 | 19.4 | 7.393 | 9.907 | 9.907 | 7.393 | 559.7628 |
| 4 | 322.49 | 788.7849 | -0.615 | 11.2 | 17.5 | 9.911 | 7.389 | 7.389 | 9.911 | 462.7444 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.134 | 22.723 | 1.65844 / 50.8 | element 1 |
| 2 | 184.173 | 11.427 | air |  |
| 3 | -147.958 | 5.054 | 1.61659 / 36.6 | element 2 |
| 4 | 213.061 | d4 | air |  |
| 5 | -1191.611 | 8.65 | 1.74400 / 44.9 | element 3 |
| 6 | -116.524 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 116.524 | 8.65 | 1.74400 / 44.9 | element 4 |
| 9 | 1191.611 | d9 | air |  |
| 10 | -213.061 | 5.054 | 1.61659 / 36.6 | element 5 |
| 11 | 147.958 | 11.427 | air |  |
| 12 | -184.173 | 22.723 | 1.65844 / 50.8 | element 6 |
| 13 | -115.134 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 331.93 | mm | 1.3277 | printed | lens table of Fourth embodiment in text.md |
| f_2 | focal length | position 2 | 342.08 | mm | 1.3683 | printed | lens table of Fourth embodiment in text.md |
| f_3 | focal length | position 3 | 338.87 | mm | 1.3555 | printed | lens table of Fourth embodiment in text.md |
| f_4 | focal length | position 4 | 322.49 | mm | 1.29 | printed | lens table of Fourth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the printed magnification.
  The distance from the original to the copy then is 1416.44, 1416.45, 1416.45, 1416.44 mm, the same
  at all four positions, which proves the table.
- The patent calls the F-number of 11.2 the "effective F-number".
- The table was read by an AI from the text of the patent and traced before it was taken.

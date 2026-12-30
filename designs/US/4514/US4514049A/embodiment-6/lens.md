# Zoom lens for a copying machine, 6 elements, 324.29 to 343.94 mm, f/11.2

- lens: US4514049A/embodiment-6
- source: US4514049A
- example: Sixth embodiment, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 324.29 to 343.94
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
| 1 | 333.77 | 507.6288 | -1.414 | 11.2 | 14.8 | 12.114 | 6.516 | 7.207 | 11.423 | 746.0986 |
| 2 | 343.94 | 626.8629 | -1 | 11.2 | 17.1 | 10.38 | 8.25 | 8.25 | 10.38 | 626.863 |
| 3 | 340.71 | 689.9748 | -0.824 | 11.2 | 19.4 | 11.678 | 6.952 | 8.676 | 9.954 | 563.7474 |
| 4 | 324.29 | 785.7737 | -0.615 | 11.2 | 17.5 | 14.503 | 4.127 | 6.88 | 11.75 | 467.9525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.27 | 10.908 | 1.60311 / 60.7 | element 1 |
| 2 | 190.225 | 23.213 | air |  |
| 3 | -140.585 | 3.527 | 1.61659 / 36.6 | element 2 |
| 4 | 241.266 | d4 | air |  |
| 5 | -908.396 | 7.771 | 1.78500 / 43.7 | element 3 |
| 6 | -118.585 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 118.585 | 7.771 | 1.78500 / 43.7 | element 4 |
| 9 | 908.396 | d9 | air |  |
| 10 | -241.266 | 3.527 | 1.61659 / 36.6 | element 5 |
| 11 | 140.585 | 23.213 | air |  |
| 12 | -190.225 | 10.908 | 1.60311 / 60.7 | element 6 |
| 13 | -115.27 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 333.77 | mm | 1.3351 | printed | lens table of Sixth embodiment in text.md |
| f_2 | focal length | position 2 | 343.94 | mm | 1.3758 | printed | lens table of Sixth embodiment in text.md |
| f_3 | focal length | position 3 | 340.71 | mm | 1.3628 | printed | lens table of Sixth embodiment in text.md |
| f_4 | focal length | position 4 | 324.29 | mm | 1.2972 | printed | lens table of Sixth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the printed magnification.
  The distance from the original to the copy then is 1419.09, 1419.08, 1419.08, 1419.08 mm, the same
  at all four positions, which proves the table.
- The patent calls the F-number of 11.2 the "effective F-number".
- The table was read by an AI from the text of the patent and traced before it was taken.

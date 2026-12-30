# Zoom lens for a copying machine, 6 elements, 322.61 to 342.13 mm, f/11.2

- lens: US4514049A/embodiment-2
- source: US4514049A
- example: Second embodiment, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 322.61 to 342.13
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
| 1 | 332.02 | 521.106 | -1.414 | 11.2 | 14.8 | 6.402 | 4.843 | 4.843 | 6.402 | 755.7759 |
| 2 | 342.13 | 638.4433 | -1 | 11.2 | 17.2 | 5.19 | 6.055 | 6.055 | 5.19 | 638.4434 |
| 3 | 338.93 | 704.4626 | -0.824 | 11.2 | 19.4 | 5.568 | 5.677 | 5.677 | 5.568 | 572.418 |
| 4 | 322.61 | 801.52 | -0.615 | 11.2 | 17.5 | 7.582 | 3.663 | 3.663 | 7.582 | 475.3557 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.693 | 19.44 | 1.65844 / 50.8 | element 1 |
| 2 | 139.426 | 9.871 | air |  |
| 3 | -147.267 | 4.366 | 1.61659 / 36.6 | element 2 |
| 4 | 185.729 | d4 | air |  |
| 5 | -7207.246 | 7.563 | 1.74400 / 44.9 | element 3 |
| 6 | -114.174 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 114.174 | 7.563 | 1.74400 / 44.9 | element 4 |
| 9 | 7207.246 | d9 | air |  |
| 10 | -185.729 | 4.366 | 1.61659 / 36.6 | element 5 |
| 11 | 147.267 | 9.871 | air |  |
| 12 | -139.426 | 19.44 | 1.65844 / 50.8 | element 6 |
| 13 | -99.693 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 332.02 | mm | 1.3281 | printed | lens table of Second embodiment in text.md |
| f_2 | focal length | position 2 | 342.13 | mm | 1.3685 | printed | lens table of Second embodiment in text.md |
| f_3 | focal length | position 3 | 338.93 | mm | 1.3557 | printed | lens table of Second embodiment in text.md |
| f_4 | focal length | position 4 | 322.61 | mm | 1.2904 | printed | lens table of Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the printed magnification.
  The distance from the original to the copy then is 1404.34, 1404.35, 1404.34, 1404.34 mm, the same
  at all four positions, which proves the table.
- The patent calls the F-number of 11.2 the "effective F-number".
- The table was read by an AI from the text of the patent and traced before it was taken.

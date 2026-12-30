# Zoom lens for a copying machine, 6 elements, 324.41 to 344.06 mm, f/11.2

- lens: US4514049A/embodiment-1
- source: US4514049A
- example: First embodiment, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 324.41 to 344.06
- f_number: 11.2
- half_field_deg: 14.7 to 17.4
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
| 1 | 333.88 | 512.5269 | -1.414 | 11.2 | 14.7 | 8.339 | 6.911 | 6.911 | 8.339 | 748.5048 |
| 2 | 344.06 | 630.5109 | -1 | 11.2 | 17.1 | 7 | 8.25 | 8.25 | 7 | 630.5109 |
| 3 | 340.83 | 696.896 | -0.824 | 11.2 | 19.3 | 7.418 | 7.832 | 7.832 | 7.418 | 564.1141 |
| 4 | 324.41 | 794.4912 | -0.615 | 11.2 | 17.4 | 9.643 | 5.607 | 5.607 | 9.643 | 466.5219 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.528 | 10.705 | 1.60311 / 60.7 | element 1 |
| 2 | 166.711 | 22.78 | air |  |
| 3 | -140.256 | 3.461 | 1.60342 / 38.0 | element 2 |
| 4 | 214.249 | d4 | air |  |
| 5 | -843 | 8.2 | 1.78500 / 43.7 | element 3 |
| 6 | -114.097 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 114.097 | 8.2 | 1.78500 / 43.7 | element 4 |
| 9 | 843 | d9 | air |  |
| 10 | -214.249 | 3.461 | 1.60342 / 38.0 | element 5 |
| 11 | 140.256 | 22.78 | air |  |
| 12 | -166.711 | 10.705 | 1.60311 / 60.7 | element 6 |
| 13 | -105.528 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 333.88 | mm | 1.3355 | printed | lens table of First embodiment in text.md |
| f_2 | focal length | position 2 | 344.06 | mm | 1.3762 | printed | lens table of First embodiment in text.md |
| f_3 | focal length | position 3 | 340.83 | mm | 1.3633 | printed | lens table of First embodiment in text.md |
| f_4 | focal length | position 4 | 324.41 | mm | 1.2976 | printed | lens table of First embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the printed magnification.
  The distance from the original to the copy then is 1412.32, 1412.31, 1412.30, 1412.31 mm, the same
  at all four positions, which proves the table.
- The patent calls the F-number of 11.2 the "effective F-number".
- The table was read by an AI from the text of the patent and traced before it was taken.

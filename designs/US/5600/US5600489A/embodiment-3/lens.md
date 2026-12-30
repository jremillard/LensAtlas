# Zoom lens for a copying machine, 6 elements, 209.7 to 185.5 mm, f/7 to 6.4

- lens: US5600489A/embodiment-3
- source: US5600489A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 209.7 to 185.5
- f_number: 7 to 6.4
- half_field_deg: not given
- magnification: -1 to -2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine by Minolta. It makes copies from half size to double size while
the original and the copy stay where they are: the front and the rear element move against the
middle group, and the whole lens moves along. It has 6 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 209.7 | 7 | not given | 412.9866 | -1 | 1.991 | 4.245 | 387.3281 |
| 2 | 185.5 | 6.4 | not given | 541.2728 | -0.5 | 12.599 | 16.391 | 236.2858 |
| 3 | 185.5 | 6.4 | not given | 262.1629 | -2 | 13 | 16 | 515.3853 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.91 | 3.6 | 1.5407 / 47.2 | element 1 |
| 2 | -184.61 | d2 | air |  |
| 3 | 39.66 | 7 | 1.7495 / 35.2 | element 2 |
| 4 | -287.93 | 4.3 | air |  |
| 5 | -124.74 | 2.2 | 1.8052 / 25.4 | element 3 |
| 6 | 38.71 | 3.5 | air |  |
| 7 | infinity | 4.6 | air | stop |
| 8 | -87.56 | 3.5 | 1.6398 / 34.6 | element 4 |
| 9 | -59.75 | 2.2 | air |  |
| 10 | 86.9 | 8 | 1.7755 / 37.9 | element 5 |
| 11 | -605.51 | d11 | air |  |
| 12 | 271.91 | 3.5 | 1.5407 / 47.2 | element 6 |
| 13 | 97.19 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 209.7 | mm | 0.44037 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.38955 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.38955 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the patent the glasses of elements 4 and 5 stand one line too high, the first of them in the
  line of the stop. In their right places they give the printed focal lengths.
- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 848.95, 848.95 and 848.95 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

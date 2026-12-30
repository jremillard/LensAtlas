# Zoom lens for a copying machine, 6 elements, 209.6 to 185.5 mm, f/7 to 6.4

- lens: US5600489A/embodiment-4
- source: US5600489A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 209.6 to 185.5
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
| 1 | 209.6 | 7 | not given | 406.6289 | -1 | 1.671 | 4.684 | 394.9811 |
| 2 | 185.5 | 6.4 | not given | 534.9423 | -0.5 | 12.589 | 16.381 | 244.0797 |
| 3 | 185.5 | 6.4 | not given | 256.0107 | -2 | 13 | 16 | 522.9797 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.35 | 3.6 | 1.4875 / 70.4 | element 1 |
| 2 | -243.37 | d2 | air |  |
| 3 | 43.92 | 7 | 1.7495 / 35.2 | element 2 |
| 4 | -176.58 | 3.9 | air |  |
| 5 | -95.11 | 2.2 | 1.8052 / 25.4 | element 3 |
| 6 | 42.63 | 3 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -183.19 | 3.5 | 1.6398 / 34.6 | element 4 |
| 9 | -222.43 | 1.8 | air |  |
| 10 | 117.83 | 8 | 1.7755 / 37.9 | element 5 |
| 11 | -90.56 | d11 | air |  |
| 12 | 224.68 | 3.5 | 1.5407 / 47.2 | element 6 |
| 13 | 90.28 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 209.6 | mm | 0.44016 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.38955 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.38955 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the patent the glasses of elements 4 and 5 stand one line too high, the first of them in the
  line of the stop. In their right places they give the printed focal lengths.
- The patent prints 48.834 for the length of the lens at position 1. The spaces add up to 45.86; the
  length is a misprint for 45.834, since the focal length and the distance from original to copy fit
  the spaces.
- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 847.47, 847.49 and 847.49 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

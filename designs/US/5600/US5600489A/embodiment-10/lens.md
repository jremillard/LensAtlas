# Zoom lens for a copying machine, 6 elements, 210 to 185 mm, f/6.4

- lens: US5600489A/embodiment-10
- source: US5600489A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 210 to 185
- f_number: 6.4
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d4 | d8 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 210 | 6.4 | not given | 409.302 | -1 | 0.49 | 1.8 | 6.7 | 2.38 | 392.6945 |
| 2 | 185 | 6.4 | not given | 528.1894 | -0.5 | 17.43 | 2 | 6.5 | 13.08 | 246.2014 |
| 3 | 185 | 6.4 | not given | 254.1564 | -2 | 15.5 | 2 | 6.5 | 15 | 520.2213 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -137.72 | 3.79 | 1.5168 / 64.2 | element 1 |
| 2 | -650 | d2 | air |  |
| 3 | 54.9 | 6.5 | 1.7130 / 53.9 | element 2 |
| 4 | 139.34 | d4 | air |  |
| 5 | 92.39 | 5 | 1.6204 / 60.3 | element 3 |
| 6 | 147.91 | 3.5 | air |  |
| 7 | -213.28 | 4.25 | 1.5927 / 35.5 | element 4 |
| 8 | 45.21 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 83.42 | 6.5 | 1.7725 / 49.8 | element 5 |
| 11 | -137.68 | d11 | air |  |
| 12 | 168.53 | 3.59 | 1.5182 / 59.0 | element 6 |
| 13 | 83.99 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 210 | mm | 0.945 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 185 | mm | 0.3885 | printed | Table 11 in text.md |
| f_3 | focal length | position 3 | 185 | mm | 0.3885 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 846.50, 846.53 and 846.51 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

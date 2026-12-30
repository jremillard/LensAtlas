# Zoom lens, 13 elements, 4.63 to 55.07 mm, f/2.06 to 2.5

- lens: US5388004A/example-3
- source: US5388004A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.63 to 55.07
- f_number: 2.06 to 2.5
- half_field_deg: 34.97 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Wide angle high magnification zoom lens having
fixed group with positive refractive power". It has 13 elements with spherical surfaces only. The
focal length is 4.63 to 55.07 mm at f/2.06 to 2.5, with a half field of 34.97 to 3.1 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d21 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.06 | 34.97 | 0.6 | 21.76 | 1.4 | 7.22 | 5.77 | 1.995721 | infinity |
| 2 | 15.51 | not given | not given | 11.79 | 10.57 | 2.59 | 3.45 | 8.34 | 2.00001 | infinity |
| 3 | 55.07 | 2.5 | 3.1 | 19.36 | 3 | 5.5 | 4.31 | 4.57 | 2.002485 | infinity |
| 4 | 4.6305 | not given | not given | 0.6 | 21.76 | 1.4 | 7.2 | 5.78 | 2.0069 | 1000 |
| 5 | 16.064 | not given | not given | 11.79 | 10.57 | 2.59 | 1.85 | 8.71 | 2.00709 | 1000 |
| 6 | 54.999 | not given | not given | 19.36 | 3 | 5.5 | 1.5 | 7.38 | 2.00244 | 1000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.966 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 25.375 | 6.5 | 1.58913 / 61.2 | element 2 |
| 3 | -175.877 | 0.2 | air |  |
| 4 | 21.464 | 4.1 | 1.6968 / 55.5 | element 3 |
| 5 | 58.764 | d5 | air |  |
| 6 | 114.725 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 7.207 | 3.7 | air |  |
| 8 | -19.62 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 9.559 | 2.2 | 1.84666 / 23.8 | element 6 |
| 10 | 65.699 | d10 | air |  |
| 11 | 61.422 | 1.85 | 1.62299 / 58.2 | element 7 |
| 12 | -23.312 | 0.2 | air |  |
| 13 | 11.699 | 2.5 | 1.48749 / 70.2 | element 8 |
| 14 | -54.075 | d14 | air |  |
| 15 | -17.891 | 0.65 | 1.6968 / 55.5 | element 9 |
| 16 | 19.373 | d16 | air |  |
| 17 | 27.449 | 2.3 | 1.6968 / 55.5 | element 10 |
| 18 | -25.503 | 0.2 | air |  |
| 19 | 12.698 | 0.6 | 1.84666 / 23.8 | element 11 |
| 20 | 6.275 | 3.3 | 1.58913 / 61.2 | element 12 |
| 21 | 359.96 | d21 | air |  |
| 22 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 15.51 | mm | 0.062 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 55.07 | mm | 0.22 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm between the second and the third lens group, without a number.
- The last positions are the printed spaces for an object at 1 m. Their focal lengths are
  calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

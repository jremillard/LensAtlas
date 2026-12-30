# Zoom lens, 14 elements, 81.844 to 195.092 mm, f/3.5

- lens: US4749268A/table-i
- source: US4749268A
- example: Table I in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.844 to 195.092
- f_number: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Autofocusing zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 81.844 to 195.092 mm at f/3.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d13 | d25 |
|---|---|---|---|---|---|---|
| 1 | 81.844 | 3.5 | 1.982 | 34.637 | 14.504 | 40 |
| 2 | 134.996 | 3.5 | 24.045 | 19.142 | 7.936 | 40 |
| 3 | 195.092 | 3.5 | 34.51 | 1.52 | 15.092 | 40 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.6 | 3 | 1.805 / 25.46 | element 1 |
| 2 | 58.3 | 9 | 1.487 / 70.44 | element 2 |
| 3 | -1215 | 0.2 | air |  |
| 4 | 92.2 | 6 | 1.487 / 70.44 | element 3 |
| 5 | -1215 | d5 | air |  |
| 6 | 820.5 | 1.5 | 1.697 / 55.46 | element 4 |
| 7 | 44.682 | 5.4 | air |  |
| 8 | -51.997 | 1.5 | 1.697 / 55.46 | element 5 |
| 9 | 42.087 | 5.3 | 1.785 / 25.7 | element 6 |
| 10 | 2199.2 | d10 | air |  |
| 11 | 138.69 | 7.5 | 1.518 / 58.96 | element 7 |
| 12 | -37.06 | 1.2 | 1.805 / 25.46 | element 8 |
| 13 | -60.172 | d13 | air |  |
| 14 | 35.135 | 6.4 | 1.518 / 58.96 | element 9 |
| 15 | 233.4 | 0.1 | air |  |
| 16 | 41.157 | 6 | 1.487 / 70.39 | element 10 |
| 17 | -250 | 1.5 | 1.806 / 40.74 | element 11 |
| 18 | 58.684 | 4.81 | air |  |
| 19 | infinity | 10.403 | air | stop |
| 20 | infinity | 13.2 | 1.517 / 64.2 | element 12 |
| 21 | infinity | 19.5 | air |  |
| 22 | -19.1 | 1.8 | 1.773 / 49.63 | element 13 |
| 23 | -37.3 | 0.2 | air |  |
| 24 | 74.114 | 3.5 | 1.581 / 40.89 | element 14 |
| 25 | -305 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.844 | mm | 0.327 | printed | Table I in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40 | mm | 1.1 | printed | Table I in text.md |
| f_2 | focal length | position 2 | 134.996 | mm | 0.54 | printed | Table I in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40 | mm | 1.1 | printed | Table I in text.md |
| f_3 | focal length | position 3 | 195.092 | mm | 0.78 | printed | Table I in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 40 | mm | 1.1 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed rounded to three decimals. With them the focal lengths come out 0.5 to 1
  percent too long and the image 0.5 to 1 mm too far back. With the five decimals of the catalog
  glasses of the same Abbe numbers this table gives 81.91, 135.03 and 195.05 mm and an image
  distance of 40.1 to 40.2 mm, as printed; the printed indices are kept here.
- The table prints the back focal length once, for all positions.
- Closest setting at the long end: spaces 34.51, 15.342 and 1.27 mm, magnification -0.1, focal
  length 143.157 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

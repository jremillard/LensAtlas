# Microscope zoom lens, 12 elements, 160 to 400 mm, f/10 to 25

- lens: US7362511B2/example-1
- source: US7362511B2
- example: Example 1, TABLE-US-00001 in text.md
- type: microscope zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 160 to 400
- f_number: 10 to 25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Zoom lens system for microscope and
microscope using the same". It has 12 elements with spherical surfaces only. The focal length is 160
to 400 mm at f/10 to 25. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 160 | 10 | not given | 7.93665 | 26.99758 | 23.06375 |
| 2 | 250 | 15.625 | not given | 32.04363 | 19.05768 | 6.89668 |
| 3 | 400 | 25 | not given | 47.6262 | 5.9635 | 4.40828 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 150 | air | stop |
| 2 | 144.041 | 5 | 1.56907 | element 1 |
| 3 | -75.914 | 2 | 1.749501 | element 2 |
| 4 | -160.021 | 4 | air |  |
| 5 | infinity | 20 | 1.568829 |  |
| 6 | infinity | 34 | air |  |
| 7 | 36.778 | 4 | 1.733997 | element 3 |
| 8 | 79.903 | 3 | 1.670029 | element 4 |
| 9 | 29.228 | d9 | air |  |
| 10 | -77.868 | 4 | 1.84666 | element 5 |
| 11 | -21.196 | 1.6 | 1.772499 | element 6 |
| 12 | 92.003 | 1.6 | air |  |
| 13 | -43.784 | 1.6 | 1.772499 | element 7 |
| 14 | -681.87 | d14 | air |  |
| 15 | -539.34 | 5.5 | 1.49782 | element 8 |
| 16 | -44.695 | 0.5 | air |  |
| 17 | 227.139 | 6.5 | 1.49782 | element 9 |
| 18 | -44.475 | 3 | 1.79504 | element 10 |
| 19 | -101.826 | d19 | air |  |
| 20 | 80.772 | 5.5 | 1.49782 | element 11 |
| 21 | -416.004 | 30 | air |  |
| 22 | -200.049 | 3 | 1.5168 | element 12 |
| 23 | -738.15 | 107.8959 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 160 | mm | 0.64 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 250 | mm | 1 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 400 | mm | 1.6 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, radii,
  thicknesses, stop.
- The middle F-number follows from the constant 16 mm entrance pupil; only the F-numbers of the two
  ends are printed.

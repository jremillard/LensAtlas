# Zoom lens, 22 elements, 9.5 to 133 mm, f/1.9

- lens: US5760967A/example-10
- source: US5760967A
- example: Example 10, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 133
- f_number: 1.9
- half_field_deg: 30.05 to 2.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 22 elements with spherical
surfaces only. The focal length is 9.5 to 133 mm at f/1.9, with a half field of 30.05 to 2.37
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d20 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.9 | 30.05 | 4.04 | 50.76 | 4 | 10.019564 |
| 2 | 30.04 | 1.9 | not given | 35.82 | 14.61 | 8.37 | 10.025219 |
| 3 | 133 | 1.9 | 2.37 | 55.42 | 2.21 | 1.17 | 10.01997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -195.633 | 2.5 | 1.81264 / 25.4 | element 1 |
| 2 | 265.594 | 9.45 | air |  |
| 3 | -426.292 | 9.71 | 1.43496 / 95.1 | element 2 |
| 4 | -111.834 | 11.06 | air |  |
| 5 | 204.485 | 13.84 | 1.49845 / 81.6 | element 3 |
| 6 | -138.386 | 0.15 | air |  |
| 7 | 93.703 | 9.2 | 1.49845 / 81.6 | element 4 |
| 8 | 423.556 | 0.5 | air |  |
| 9 | 58.185 | 6.91 | 1.69979 / 55.5 | element 5 |
| 10 | 87.331 | d10 | air |  |
| 11 | 80.391 | 1 | 1.82017 / 46.6 | element 6 |
| 12 | 18.692 | 4.14 | air |  |
| 13 | -238.72 | 0.8 | 1.80811 / 46.6 | element 7 |
| 14 | 145.498 | 3.87 | air |  |
| 15 | -20.408 | 0.8 | 1.77621 / 49.6 | element 8 |
| 16 | 31.768 | 4.59 | 1.85501 / 23.9 | element 9 |
| 17 | -47.214 | d17 | air |  |
| 18 | -28.33 | 0.9 | 1.77621 / 49.6 | element 10 |
| 19 | 35.471 | 4.05 | 1.81265 / 25.4 | element 11 |
| 20 | -443.149 | d20 | air |  |
| 21 | infinity | 1.83 | air | stop |
| 22 | 255.001 | 5.26 | 1.67 / 48.3 | element 12 |
| 23 | -32.996 | 0.1 | air |  |
| 24 | 74.089 | 6.99 | 1.51678 / 54.7 | element 13 |
| 25 | -25.634 | 1.4 | 1.82017 / 46.6 | element 14 |
| 26 | -321.971 | 0.1 | air |  |
| 27 | 50.076 | 7.25 | 1.58482 / 40.8 | element 15 |
| 28 | -29.928 | 1.5 | 1.82017 / 46.6 | element 16 |
| 29 | 133.074 | 14.6 | air |  |
| 30 | 296.818 | 6.78 | 1.51825 / 64.2 | element 17 |
| 31 | -34.609 | 0.15 | air |  |
| 32 | -198.343 | 1.5 | 1.83932 / 37.2 | element 18 |
| 33 | 32.919 | 6.67 | 1.48915 / 70.2 | element 19 |
| 34 | -107.263 | 0.15 | air |  |
| 35 | 72.631 | 8.42 | 1.51825 / 64.2 | element 20 |
| 36 | -26.857 | 1.4 | 1.83932 / 37.2 | element 21 |
| 37 | -101.491 | 0.15 | air |  |
| 38 | 69.958 | 6.28 | 1.48915 / 70.2 | element 22 |
| 39 | -56.304 | 3.4 | air |  |
| 40 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 30.04 | mm | 0.12 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 133 | mm | 0.532 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 1 is printed as 195.633 and taken as -195.633. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Index: the patent says that the index is at the d line, but its glasses are known glasses that
  have this index at the e line (546.1 nm), and none fits the d line. For example, 1.81264 / 25.4 is
  the glass with 1.80518 at the d line. So the line named in the patent is probably wrong. The file
  keeps the d line, as the patent says.

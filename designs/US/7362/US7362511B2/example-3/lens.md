# Microscope zoom lens, 12 elements, 160 to 400 mm, f/10 to 25

- lens: US7362511B2/example-3
- source: US7362511B2
- example: Example 3, TABLE-US-00003 in text.md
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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 160 | 10 | not given | 7.93531 | 26.78329 | 23.30197 |
| 2 | 250 | 15.625 | not given | 31.71283 | 18.89774 | 7.41 |
| 3 | 400 | 25 | not given | 47.12635 | 5.88585 | 5.00838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 150 | air | stop |
| 2 | 144.041 | 4.5 | 1.56907 | element 1 |
| 3 | -75.627 | 2.5 | 1.7495 | element 2 |
| 4 | -160.021 | 53 | air |  |
| 5 | 38.488 | 4 | 1.734 | element 3 |
| 6 | 110.92 | 3 | 1.67003 | element 4 |
| 7 | 30.32 | d7 | air |  |
| 8 | -54.218 | 4 | 1.84666 | element 5 |
| 9 | -19.0995 | 1.6 | 1.7725 | element 6 |
| 10 | 100.069 | 1.6 | air |  |
| 11 | -42.821 | 1.6 | 1.7725 | element 7 |
| 12 | -157.1661 | d12 | air |  |
| 13 | 6579 | 5.5 | 1.49782 | element 8 |
| 14 | -47.914 | 0.5 | air |  |
| 15 | 336.83 | 6.5 | 1.49782 | element 9 |
| 16 | -42.799 | 3 | 1.79504 | element 10 |
| 17 | -93.294 | d17 | air |  |
| 18 | 104.482 | 5 | 1.49782 | element 11 |
| 19 | -196.418 | 27.5 | air |  |
| 20 | -104.482 | 3 | 1.5168 | element 12 |
| 21 | -154.71 | 113.1033 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 160 | mm | 0.64 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 250 | mm | 1 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 400 | mm | 1.6 | printed | TABLE-US-00003 or the text next to it |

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

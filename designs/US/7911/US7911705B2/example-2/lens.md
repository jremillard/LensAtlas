# Zoom lens, 17 elements, 42.51 to 31.1 mm, f/2.5

- lens: US7911705B2/example-2
- source: US7911705B2
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 42.51 to 31.1
- f_number: 2.5
- half_field_deg: 20.74 to 27.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Projection lens and projector". It has 17
elements with spherical surfaces only. The focal length is 42.51 to 31.1 mm at f/2.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 | d22 |
|---|---|---|---|---|---|---|
| 1 | 42.51 | 2.5 | 20.74 | 64.135 | 68.375 | 4.016 |
| 2 | 36.8 | 2.5 | 23.63 | 87.52 | 36.046 | 12.96 |
| 3 | 31.1 | 2.5 | 27.37 | 119.446 | 4.048 | 13.031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.914 | 13.688 | 1.5168 / 64.2 | element 1 |
| 2 | 4111.673 | 0.3 | air |  |
| 3 | 126.7 | 5 | 1.62299 / 58.12 | element 2 |
| 4 | 59.838 | 17.863 | air |  |
| 5 | -487.327 | 4 | 1.62299 / 58.12 | element 3 |
| 6 | 69.775 | 16.99 | air |  |
| 7 | -135.987 | 3.5 | 1.48749 / 70.44 | element 4 |
| 8 | 110.92 | 13.163 | air |  |
| 9 | -297.722 | 4 | 1.62004 / 36.29 | element 5 |
| 10 | 182.301 | 2.692 | air |  |
| 11 | 167.869 | 15.859 | 1.713 / 53.94 | element 6 |
| 12 | -86.701 | d12 | air |  |
| 13 | -82.787 | 3.5 | 1.53172 / 48.84 | element 7 |
| 14 | 158.884 | 2.082 | air |  |
| 15 | 168.714 | 12.878 | 1.48749 / 70.44 | element 8 |
| 16 | -77.261 | 0.3 | air |  |
| 17 | 143.584 | 7.702 | 1.497 / 81.61 | element 9 |
| 18 | -379.331 | d18 | air |  |
| 19 | -196.436 | 2.5 | 1.497 / 81.61 | element 10 |
| 20 | 75.757 | 20.746 | air |  |
| 21 | 117.572 | 6.032 | 1.6727 / 32.17 | element 11 |
| 22 | 34246.575 | d22 | air |  |
| 23 | infinity | 31.325 | air | stop |
| 24 | -7727.975 | 3.5 | 1.48749 / 70.44 | element 12 |
| 25 | 59.705 | 3.113 | air |  |
| 26 | 65.511 | 10.307 | 1.497 / 81.61 | element 13 |
| 27 | -120.777 | 50.798 | air |  |
| 28 | 118.67 | 9.002 | 1.497 / 81.61 | element 14 |
| 29 | -71.036 | 1.607 | air |  |
| 30 | -76.12 | 3 | 1.8061 / 40.72 | element 15 |
| 31 | 62.865 | 4.142 | air |  |
| 32 | 83.25 | 7.796 | 1.497 / 81.61 | element 16 |
| 33 | -260.727 | 0.8 | air |  |
| 34 | 76.999 | 9.968 | 1.497 / 81.61 | element 17 |
| 35 | -114.817 | 15.3 | air |  |
| 36 | infinity | 85 | 1.5168 / 64.2 |  |
| 37 | infinity | 3 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.51 | mm | 0.17 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 36.8 | mm | 0.147 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 31.1 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Field: the drawings print the tangent of the angle at the outermost rays, 0.5176, 0.4375 and
  0.3787. The angles are calculated from it. The largest one belongs to the wide-angle end
  (position 3): only then is the image height the same, 16.1 mm, at all positions.

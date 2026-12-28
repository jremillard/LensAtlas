# Zoom lens, 17 elements, 71.4 to 294 mm, f/3.99 to 5.75

- lens: US7158315B2/table-7
- source: US7158315B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 3.99 to 5.75
- half_field_deg: 17.37 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/3.99 to 5.75, with a half field of
17.37 to 4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 3.99 | 17.37 | 4.03725 | 34.46408 | 23.89184 | 40.000189 |
| 2 | 134.9 | 4.52 | 8.985 | 36.57205 | 20.96534 | 23.91724 | 50.654798 |
| 3 | 294 | 5.75 | 4.15 | 57.18679 | 1 | 24.20639 | 75.000081 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.3146 | 1.8 | 1.800999 / 34.97 | element 1 |
| 2 | 60.1527 | 9.0323 | 1.496999 / 81.54 | element 2 |
| 3 | -249.0431 | 0.2 | air |  |
| 4 | 80.8726 | 2.776 | 1.48749 / 70.23 | element 3 |
| 5 | 103.7057 | d5 | air |  |
| 6 | 67.7254 | 1.4 | 1.72825 / 28.46 | element 4 |
| 7 | 34.142 | 4.4733 | air |  |
| 8 | -56.4538 | 1.4 | 1.620411 / 60.29 | element 5 |
| 9 | 40.9332 | 3.9004 | 1.84666 / 23.78 | element 6 |
| 10 | -339.3969 | 1.7837 | air |  |
| 11 | -50.6122 | 1.4 | 1.733997 / 51.47 | element 7 |
| 12 | -623.8156 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 102.7196 | 3.8033 | 1.639999 / 60.08 | element 8 |
| 15 | -83.7403 | 0.2 | air |  |
| 16 | 51.782 | 5.2043 | 1.496999 / 81.54 | element 9 |
| 17 | -63.2478 | 1.4 | 1.800999 / 34.97 | element 10 |
| 18 | 327.7985 | 0.2 | air |  |
| 19 | 41.615 | 3.5656 | 1.804 / 46.57 | element 11 |
| 20 | 67.498 | d20 | air |  |
| 21 | 65.4401 | 1.4 | 1.84666 / 23.78 | element 12 |
| 22 | 20.9137 | 3.9266 | 1.48749 / 70.23 | element 13 |
| 23 | -450.5603 | 4.1017 | air |  |
| 24 | 167.106 | 3.8379 | 1.72825 / 28.46 | element 14 |
| 25 | -25.2899 | 0.2 | air |  |
| 26 | -25.2945 | 1.4 | 1.806098 / 40.92 | element 15 |
| 27 | 36.0693 | 4.0874 | air |  |
| 28 | 32.4764 | 4.5076 | 1.698947 / 30.13 | element 16 |
| 29 | -134.5935 | 4.2066 | air |  |
| 30 | -31.0368 | 1.4 | 1.639999 / 60.08 | element 17 |
| 31 | -108.8255 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.

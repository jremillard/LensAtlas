# Zoom lens, 9 elements, 14.49 to 40.537 mm, f/3.64 to 5.83

- lens: US9432586B2/embodiment-2
- source: US9432586B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.537
- f_number: 3.64 to 5.83
- half_field_deg: 39.94 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 9 elements and 2 aspheric
surfaces. The focal length is 14.49 to 40.537 mm at f/3.64 to 5.83, with a half field of 39.94 to
14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4902 | 3.64036 | 39.9416 | 21.2532 | 1.7859 | 8.7725 | 14.204603 |
| 2 | 24.2365 | 5.20117 | 24.2653 | 8.4036 | 4.6091 | 13.7459 | 14.196341 |
| 3 | 40.5374 | 5.82518 | 14.7516 | 0.8724 | 8.2329 | 22.7068 | 14.213068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.4892 | 0.8 | 1.8061 / 33.3 | element 1 |
| 2 | 11.3208 | 4.7009 | air |  |
| 3 | -62.6101 | 0.7 | 1.5168 / 64.2 | element 2 |
| 4 | 19.2939 | 1.0931 | air |  |
| 5 | 16.486 | 2.0305 | 1.84666 / 23.8 | element 3 |
| 6 | 32.5387 | d6 | air |  |
| 7 | 13.4826 | 1.981 | 1.80755 / 40.9 | element 4, asphere |
| 8 | -106.7295 | 1.0225 | air | asphere |
| 9 | infinity | 2.1891 | air | stop |
| 10 | -24.0785 | 0.5 | 1.8061 / 33.3 | element 5 |
| 11 | 8.7313 | 2.8539 | 1.56384 / 60.8 | element 6 |
| 12 | -14.3123 | 1 | air |  |
| 13 | 33.2664 | 1.5 | 1.71295 / 55.3 | element 7 |
| 14 | -138.9858 | d14 | air |  |
| 15 | -92.6771 | 0.6 | 1.6168 / 39.5 | element 8 |
| 16 | 14.064 | d16 | air |  |
| 17 | 59.1345 | 3.572 | 1.76411 / 46.5 | element 9 |
| 18 | -49.6641 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -3.05232E-05 | 6.20133E-06 | -2.88868E-07 | 6.0448E-09 |
| 8 | 0 | 1.49733E-05 | 6.70981E-06 | -3.36836E-07 | 7.25149E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4902 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.20448 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.9416 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.2365 | mm | 0.0969 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.19606 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 40.5374 | mm | 0.162 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.21235 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

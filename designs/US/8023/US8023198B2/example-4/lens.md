# Zoom lens, 7 elements, 6.87 to 25.9 mm, f/3.01 to 6.97

- lens: US8023198B2/example-4
- source: US8023198B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 25.9
- f_number: 3.01 to 6.97
- half_field_deg: 32.24 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Lens system and optical apparatus having this lens
system". It has 7 elements and 3 aspheric surfaces. The focal length is 6.87 to 25.9 mm at f/3.01 to
6.97, with a half field of 32.24 to 9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.05.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6.87 | 3.01 | 32.24 | 12.93 | 4.38 | 2.72 |
| 2 | 13.34 | 4.36 | not given | 4.83 | 10.4 | 2.33 |
| 3 | 25.9 | 6.97 | 9 | 0.65 | 21.3 | 1.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.8098 | 0.8 | 1.883 / 40.77 | element 1 |
| 2 | 6.3574 | 0.7 | air |  |
| 3 | 7.8612 | 0.9 | 1.5327 / 56.19 | element 2, asphere |
| 4 | 7.1139 | 0.7 | air | asphere |
| 5 | 9.2797 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 25.4891 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 5.6968 | 1.7 | 1.58313 / 59.38 | element 4, asphere |
| 9 | -15.8471 | 0.1 | air |  |
| 10 | 6.1788 | 1.7 | 1.7725 / 49.61 | element 5 |
| 11 | -13.669 | 0.6 | 1.85026 / 32.35 | element 6 |
| 12 | 3.3628 | 0.6 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 46.2953 | 1.9 | 1.5327 / 56.19 | element 7 |
| 15 | -14.5407 | d15 | air |  |
| 16 | infinity | 0.3 | 1.54437 / 70.51 |  |
| 17 | infinity | 0.4 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.337 | -1.0427E-03 | 4.0949E-05 | -1.2169E-06 | 9.3754E-08 |
| 4 | -0.269 | -1.3117E-03 | 6.683E-05 | -3.615E-06 | 1.7574E-07 |
| 8 | -0.877 | -2.4656E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.34 | mm | 0.0534 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 25.9 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Field: the plots of the patent are labelled up to this height.

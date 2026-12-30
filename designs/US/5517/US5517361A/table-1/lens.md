# Zoom lens, 17 elements, 35.989 to 102 mm, f/2.9

- lens: US5517361A/table-1
- source: US5517361A
- example: Table 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.989 to 102
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements and 2
aspheric surfaces. The focal length is 35.989 to 102 mm at f/2.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d14 | d21 | d31 |
|---|---|---|---|---|---|
| 1 | 35.989 | 2.806 | 15.732 | 12.607 | 38 |
| 2 | 60 | 14.757 | 8.124 | 8.264 | 46.853 |
| 3 | 102 | 25.543 | 1.007 | 4.595 | 53.956 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.645 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 59.517 | 10.5 | 1.64 / 60 | element 2 |
| 3 | -376.387 | 0.1 | air |  |
| 4 | 37.183 | 6 | 1.64 / 60 | element 3 |
| 5 | 59.992 | d5 | air |  |
| 6 | 87.405 | 1.5 | 1.713 / 54 | element 4, asphere |
| 7 | 19.864 | 6.75 | air |  |
| 8 | -32.164 | 1.6 | 1.84042 / 43.3 | element 5 |
| 9 | 21.087 | 4.1 | 1.64831 / 33.8 | element 6 |
| 10 | 81.007 | 0.1 | air |  |
| 11 | 46.411 | 6.5 | 1.80458 / 25.5 | element 7 |
| 12 | -25.3 | 0.3 | air |  |
| 13 | -23.516 | 1.6 | 1.90265 / 35.8 | element 8 |
| 14 | -138.684 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 67.493 | 10 | 1.5168 / 64.1 | element 9 |
| 17 | -23.192 | 1.6 | 1.79631 / 40.9 | element 10 |
| 18 | -65.46 | 0.1 | air |  |
| 19 | 46.891 | 9 | 1.5168 / 64.1 | element 11 |
| 20 | -37.923 | 1.6 | 1.90265 / 35.8 | element 12 |
| 21 | -117.581 | d21 | air |  |
| 22 | 88.737 | 11 | 1.713 / 54 | element 13 |
| 23 | -26.113 | 2 | 1.79631 / 40.9 | element 14 |
| 24 | -52.107 | 0 | air |  |
| 25 | infinity | 0.1 | air |  |
| 26 | 35.965 | 6 | 1.62041 / 60.3 | element 15 |
| 27 | 7948.096 | 5 | air |  |
| 28 | -49.252 | 2 | 1.84042 / 43.3 | element 16 |
| 29 | 38.984 | 4 | air |  |
| 30 | 79.307 | 3.6 | 1.5168 / 64.1 | element 17, asphere |
| 31 | -817.793 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 13.43 | 3.417E-06 | 1.153E-09 | -2.617E-11 | 1.721E-13 |
| 30 | -23.32 | -2.269E-06 | 5.027E-09 | -4.432E-11 | 1.145E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.989 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38 | mm | 0.215934 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.853 | mm | 0.36 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 53.956 | mm | 0.612 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of surfaces prints 16.732 for the space behind surface 14, the table of the changing
  spaces 15.732 for position 1. The printed focal length follows with 15.732.
- Surface 25 (plane, in air) is printed without a word about its use.
- The table also gives three positions for an object at 890 mm from the film.
- The table was read by an AI from the text of the patent and traced before it was taken.

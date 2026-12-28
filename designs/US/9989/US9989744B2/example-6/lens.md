# Zoom lens, 16 elements, 10.3 to 96.999 mm, f/3.5 to 5.62

- lens: US9989744B2/example-6
- source: US9989744B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 96.999
- f_number: 3.5 to 5.62
- half_field_deg: 39.9 to 4.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification optical system". It has 16 elements and 3
aspheric surfaces. The focal length is 10.3 to 96.999 mm at f/3.5 to 5.62, with a half field of 39.9
to 4.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.30001 | 3.5 | 39.90076 | 1.99991 | 18.5344 | 3.76478 | 3.54181 | 8.01786 | 14.702843 |
| 2 | 49.99971 | 5.2 | 9.0193 | 30.68218 | 4.14191 | 2.96318 | 4.34341 | 3.30678 | 35.077285 |
| 3 | 96.99932 | 5.62 | 4.6861 | 41.26022 | 2 | 1.4 | 5.90655 | 3.30001 | 37.114516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.8692 | 1.6 | 1.949665 / 27.56 | element 1 |
| 2 | 44.3736 | 6.8398 | 1.49782 / 82.51 | element 2 |
| 3 | -243.5058 | 0.1 | air |  |
| 4 | 45.3756 | 5.3508 | 1.8679 / 41.78 | element 3 |
| 5 | 311.4136 | d5 | air |  |
| 6 | 89.0243 | 1.2 | 1.83481 / 42.73 | element 4, asphere |
| 7 | 8.49 | 3.7581 | air |  |
| 8 | -15.7255 | 1 | 1.83481 / 42.73 | element 5 |
| 9 | 250 | 0.1 | air |  |
| 10 | 25.2749 | 3.2925 | 1.80809 / 22.74 | element 6 |
| 11 | -17.475 | 0.548 | air |  |
| 12 | -12.6196 | 1 | 1.816 / 46.59 | element 7 |
| 13 | -33.4252 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 29.1681 | 1 | 1.889044 / 39.77 | element 8 |
| 16 | 18.2404 | 3.2071 | 1.593125 / 66.16 | element 9 |
| 17 | -26.5261 | d17 | air |  |
| 18 | 14.2857 | 3.5654 | 1.49782 / 82.51 | element 10 |
| 19 | -21.9776 | 1 | 1.902 / 25.23 | element 11 |
| 20 | -82.8398 | 2.2052 | air |  |
| 21 | -52.3071 | 1 | 1.848976 / 43.01 | element 12, asphere |
| 22 | 9.1414 | 2.6915 | 1.95 / 29.37 | element 13 |
| 23 | 25.8642 | d23 | air |  |
| 24 | 35.4414 | 3.335 | 1.58913 / 61.22 | element 14, asphere |
| 25 | -21.3191 | 0.3 | air |  |
| 26 | 42.31 | 4.4029 | 1.58144 / 40.98 | element 15 |
| 27 | -10.1979 | 1.2 | 1.954 / 33.46 | element 16 |
| 28 | -300.4717 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.45801E-05 | -1.3852E-07 | -5.59965E-11 | 1.2603E-11 |
| 21 | 0 | 1.74477E-06 | 1.28096E-07 | -2.63692E-09 | 0 |
| 24 | 0 | -1.22983E-05 | 1.47314E-07 | -5.48742E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.30001 | mm | 0.0412 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.70262 | mm | 0.0588 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.90076 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 49.99971 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.07621 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 96.99932 | mm | 0.388 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.11281 | mm | 0.148 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

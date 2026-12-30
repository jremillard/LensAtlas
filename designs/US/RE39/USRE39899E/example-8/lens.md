# Zoom lens, 9 elements, 4.093 to 11.875 mm, f/2.02 to 2.8

- lens: USRE39899E/example-8
- source: USRE39899E
- example: Example 8, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.093 to 11.875
- f_number: 2.02 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and 2
aspheric surfaces. The focal length is 4.093 to 11.875 mm at f/2.02 to 2.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.093 | 2.02 | 0.63 | 7.87 | 4.43 | 1.26 | 4.526978 |
| 2 | 7.041 | 2.33 | 4.63 | 3.87 | 2.75 | 2.05 | 5.413909 |
| 3 | 11.875 | 2.8 | 7.56 | 0.94 | 0.84 | 2.48 | 6.901361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.108 | 0.94 | 1.84666 / 23.78 | element 1 |
| 2 | 12.307 | 0.14 | air |  |
| 3 | 12.753 | 3.1 | 1.7725 / 49.6 | element 2 |
| 4 | 122.843 | d4 | air |  |
| 5 | 26.311 | 0.63 | 1.7725 / 49.6 | element 3 |
| 6 | 4.431 | 2.94 | air |  |
| 7 | -26.32 | 0.59 | 1.5725 / 57.74 | element 4 |
| 8 | 4.874 | 2.27 | 1.801 / 34.97 | element 5 |
| 9 | 32.145 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 8.399 | 1.78 | 1.58913 / 61.3 | element 6, asphere |
| 12 | -20.918 | 0.13 | air |  |
| 13 | 10.353 | 3.13 | 1.7725 / 49.6 | element 7 |
| 14 | -5.691 | 0.56 | 1.68893 / 31.07 | element 8 |
| 15 | 4.778 | d15 | air |  |
| 16 | 8.696 | 3.13 | 1.58913 / 61.3 | element 9, asphere |
| 17 | -16.508 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.74324E-04 | 2.42146E-05 | -2.49585E-06 | -1.17216E-07 |
| 16 | 0 | -6.18094E-04 | -7.96643E-05 | -1.16593E-06 | -6.32501E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.093 | mm | 0.0164 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 7.041 | mm | 0.0282 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 11.875 | mm | 0.0475 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 2.5 mm at position 1: no field angle is given for it.
- Image height 2.5 mm at position 2: no field angle is given for it.
- Image height 2.5 mm at position 3: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 11, A8. The table gives 2.49585E-06, and this file uses -2.49585E-06
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 8 times smaller, and over the field about 7 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- The focus on the axis is not sharp at position 1 with the printed numbers and F-number. A number
  may be misprinted in the patent.
- Field: the patent prints this height for every position.

# Camera lens, 21 elements, 81.6 mm, f/4.5

- lens: US8405915B2/example-13
- source: US8405915B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.5
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements and one aspheric surface. The focal
length is 81.6 mm at f/4.5, with a half field of 14.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.5273 | 3.6 | 1.83481 / 42.7 | element 1 |
| 2 | 75.289 | 8.6 | 1.49782 / 82.6 | element 2 |
| 3 | 468.3641 | 0.1 | air |  |
| 4 | 106.0385 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | -928.7919 | 11.5037 | air |  |
| 6 | 87.6 | 3.2 | 1.84666 / 23.8 | element 4 |
| 7 | 63.011 | 8.8 | 1.58913 / 61.2 | element 5 |
| 8 | 553.3485 | 2.0055 | air |  |
| 9 | 949.914 | 2 | 1.7905 / 45 | element 6, asphere |
| 10 | 72.9166 | 4.2 | air |  |
| 11 | -105.9661 | 2 | 1.755 / 52.3 | element 7 |
| 12 | 36.639 | 6.1 | 1.80809 / 22.8 | element 8 |
| 13 | -262.3986 | 1.8 | air |  |
| 14 | -62.0851 | 1.7 | 1.804 / 46.6 | element 9 |
| 15 | 89.8014 | 47.4566 | air |  |
| 16 | 156.9157 | 4.1 | 1.744 / 44.8 | element 10 |
| 17 | -87.6277 | 0.1 | air |  |
| 18 | 64.6661 | 6.2 | 1.603 / 65.5 | element 11 |
| 19 | -64.645 | 1.8 | 1.84666 / 23.8 | element 12 |
| 20 | -1644.6864 | 0.1 | air |  |
| 21 | 62.7701 | 2.4 | 1.48749 / 70.5 | element 13 |
| 22 | 114.6467 | 14.0706 | air |  |
| 23 | 114.8569 | 1.3 | 1.62004 / 36.2 | element 14 |
| 24 | 54.8911 | 1.8 | air |  |
| 25 | -92.2541 | 3.1 | 1.79504 / 28.7 | element 15 |
| 26 | -27.018 | 1.3 | 1.744 / 44.8 | element 16 |
| 27 | 193.5011 | 4.1 | air |  |
| 28 | infinity | 27.0683 | air | stop |
| 29 | 27.2612 | 4.4 | 1.48749 / 70.5 | element 17 |
| 30 | 298.2465 | 6.2 | air |  |
| 31 | 61.8805 | 1.3 | 1.7552 / 27.5 | element 18 |
| 32 | 17.991 | 7.7 | 1.51823 / 58.9 | element 19 |
| 33 | -53.6762 | 5.8957 | air |  |
| 34 | -27.3003 | 1.3 | 1.804 / 46.6 | element 20 |
| 35 | 27.306 | 5.7 | 1.78472 / 25.7 | element 21 |
| 36 | -81.4626 | 49.175574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.2623E-06 | 2.9682E-10 | 5.787E-13 | -1.2302E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 49.1754 | mm | 0.197 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

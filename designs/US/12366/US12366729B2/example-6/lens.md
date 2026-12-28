# Telephoto lens, 18 elements, 390 mm, f/2.9

- lens: US12366729B2/example-6
- source: US12366729B2
- example: Example 6, TABLE-US-00016 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 18 elements with spherical surfaces only. The focal length
is 390 mm at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.1505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 414.8764 | 8.7 | 1.5186 / 69.89 | element 1 |
| 2 | 102533.89 | 0.1 | air |  |
| 3 | 217.095 | 12 | 1.433852 / 95.25 | element 2 |
| 4 | 1386.6916 | 104.7213 | air |  |
| 5 | 139.4073 | 11.5 | 1.433852 / 95.25 | element 3 |
| 6 | -424.7939 | 1.8871 | air |  |
| 7 | -416.7878 | 3 | 1.68376 / 37.64 | element 4 |
| 8 | 218.3903 | 60.0262 | air |  |
| 9 | 95.8113 | 6.6 | 1.66382 / 27.35 | element 5 |
| 10 | -2146.8008 | 0.1 | air |  |
| 11 | -1472.0872 | 1.8 | 1.737999 / 32.26 | element 6 |
| 12 | 53.2664 | 8.8 | 1.49782 / 82.57 | element 7 |
| 13 | -1111.1147 | 0.2 | air |  |
| 14 | 66.4966 | 6.5 | 1.49782 / 82.57 | element 8 |
| 15 | 592.845 | 4.5084 | air |  |
| 16 | 659.6101 | 3.5 | 1.75575 / 24.71 | element 9 |
| 17 | -8880.2436 | 1.8 | 1.804 / 46.6 | element 10 |
| 18 | 50.2599 | 18.7153 | air |  |
| 19 | infinity | 7.521 | air | stop |
| 20 | -203.9986 | 1.8 | 1.910822 / 35.25 | element 11 |
| 21 | 133.9496 | 3.3656 | air |  |
| 22 | -83.0862 | 4.1 | 1.846663 / 23.78 | element 12 |
| 23 | -41.3019 | 1.8 | 1.49782 / 82.57 | element 13 |
| 24 | 219.2608 | 4.6 | air |  |
| 25 | 72.9679 | 3.8 | 1.654115 / 39.68 | element 14 |
| 26 | 730.7596 | 37.1979 | air |  |
| 27 | 58.5088 | 5.5 | 1.6968 / 55.52 | element 15 |
| 28 | -497.4874 | 10 | air |  |
| 29 | infinity | 1.5 | 1.5168 / 63.88 |  |
| 30 | infinity | 0.1 | air |  |
| 31 | 66.4007 | 1.5 | 1.804 / 46.6 | element 16 |
| 32 | 27.7295 | 8.8 | 1.61266 / 44.46 | element 17 |
| 33 | -249.5278 | 4.0868 | air |  |
| 34 | -68.1638 | 1.5 | 2.000694 / 25.46 | element 18 |
| 35 | 245.2521 | 53.9997 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 389.9999 | mm | 1.56 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 53.9997 | mm | 0.216 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.1505 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

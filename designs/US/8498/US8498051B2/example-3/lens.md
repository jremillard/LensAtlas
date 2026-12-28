# Zoom lens, 16 elements, 7.35 to 74.5 mm, f/3.69 to 5.57

- lens: US8498051B2/example-3
- source: US8498051B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.35 to 74.5
- f_number: 3.69 to 5.57
- half_field_deg: 39.2 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for forming an image". It has 16 elements and 3 aspheric surfaces. The focal length is 7.35 to 74.5
mm at f/3.69 to 5.57, with a half field of 39.2 to 4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.35 | 3.69 | 39.2 | 1.2285 | 13.9807 | 2.996 | 2.0137 | 1.761297 |
| 2 | 26.7 | 5.08 | 11.8 | 18.3628 | 4.5865 | 1.2072 | 14.9775 | 1.761345 |
| 3 | 74.5 | 5.57 | 4.3 | 31.4442 | 0.9995 | 0.9963 | 19.0649 | 1.761031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.5315 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 33.4047 | 6.5 | 1.49782 / 82.52 | element 2 |
| 3 | -381.5022 | 0.1 | air |  |
| 4 | 32.5444 | 4 | 1.603001 / 65.44 | element 3 |
| 5 | 200.3752 | d5 | air |  |
| 6 | 70 | 0.9 | 1.77377 / 47.18 | element 4 |
| 7 | 7.0999 | 3.5 | air | asphere |
| 8 | -20.2833 | 0.9 | 1.816 / 46.62 | element 5 |
| 9 | 24.691 | 0.1 | air |  |
| 10 | 13.7828 | 2.8 | 1.84666 / 23.78 | element 6 |
| 11 | -18.9991 | 0.4 | air |  |
| 12 | -13.175 | 0.9 | 1.816 / 46.62 | element 7 |
| 13 | 74.5011 | d13 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 12.2399 | 2 | 1.603001 / 65.44 | element 8 |
| 16 | -26.3127 | 0.1 | air |  |
| 17 | 13.1192 | 2 | 1.49782 / 82.56 | element 9 |
| 18 | -15.4816 | 0.8 | 1.755199 / 27.51 | element 10 |
| 19 | infinity | 1.5 | air |  |
| 20 | -14.9175 | 0.9 | 1.77377 / 47.18 | element 11, asphere |
| 21 | 20.2985 | 1.5 | 1.805181 / 25.42 | element 12 |
| 22 | 60.5033 | 1 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | 12.7064 | 2.2 | 1.6935 / 53.22 | element 13 |
| 25 | -28.4147 | 0.1 | air | asphere |
| 26 | 15.8926 | 2.2 | 1.48749 / 70.23 | element 14 |
| 27 | -12.0468 | 0.9 | 1.799516 / 42.22 | element 15 |
| 28 | 12.352 | 6 | air |  |
| 29 | 19.2289 | 2 | 1.51633 / 64.14 | element 16 |
| 30 | -400 | d30 | air |  |
| 31 | infinity | 2 | 1.54437 / 70.51 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0197 | -7.9393E-07 | -1.0569E-06 | 1.4452E-08 | 2.072E-10 |
| 20 | -0.8992 | 4.3959E-05 | -1.186E-07 | 3.8031E-07 | -2.4485E-08 |
| 25 | -6.6785 | 2.3327E-04 | 1.0279E-06 | -4.8588E-08 | 8.7061E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.35 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.76 | mm | 0.00704 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.2 deg, position 1 | 5.7 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 26.7 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.76 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 74.5 | mm | 0.298 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.76 | mm | 0.0372 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

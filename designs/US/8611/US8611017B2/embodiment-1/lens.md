# Zoom lens, 8 elements, 4.702 to 13.4 mm, f/3.65 to 5.37

- lens: US8611017B2/embodiment-1
- source: US8611017B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.702 to 13.4
- f_number: 3.65 to 5.37
- half_field_deg: 35.31 to 13.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and image pickup device having
the same". It has 8 elements and 9 aspheric surfaces. The focal length is 4.702 to 13.4 mm at f/3.65
to 5.37, with a half field of 35.31 to 13.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7016 | 3.6467 | 35.31 | 5.80334 | 1.23307 | 1.7475 | 0.2 |
| 2 | 7.8998 | 4.0505 | 21.41 | 3.35362 | 3.88326 | 0.86707 | 0.8789 |
| 3 | 13.3996 | 5.3651 | 13.35 | 0.40097 | 5.82001 | 0.58411 | 2.17938 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.453 | 0.5494 | 1.54454 / 55.9 | element 1, asphere |
| 2 | 8.4303 | 0.5023 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 22.7777 | d3 | air | asphere |
| 4 | 2.7282 | 0.865 | 1.54454 / 55.9 | element 3, asphere |
| 5 | -22300 | 0.2 | air |  |
| 6 | infinity | 0.1574 | air | stop |
| 7 | 6.4867 | 0.7613 | 1.54454 / 55.9 | element 4, asphere |
| 8 | -281.4788 | 0.4194 | 1.63227 / 23.26 | element 5 |
| 9 | 3.4869 | d9 | air | asphere |
| 10 | -141500 | 1.2518 | 1.54454 / 55.9 | element 6, asphere |
| 11 | -4.9634 | 1.06 | 1.60687 / 27.03 | element 7 |
| 12 | -3.1693 | d12 | air | asphere |
| 13 | -2.6481 | 0.45 | 1.53071 / 55.67 | element 8, asphere |
| 14 | -921.2656 | d14 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.3996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.9888 | 3.2608E-03 | -8.4137E-05 | 1.6779E-06 | 0 |
| 2 | -2.7726 | 6.516E-03 | -3.3294E-04 | 0 | 0 |
| 3 | 39.4145 | 2.4081E-03 | -6.8952E-05 | -1.9995E-06 | 0 |
| 4 | -0.2656 | 2.0473E-03 | 7.0232E-05 | 2.9689E-04 | -1.9357E-05 |
| 7 | -6.6415 | -4.4344E-03 | -1.683E-03 | -1.3342E-04 | -5.5023E-05 |
| 9 | -0.3699 | 5.6352E-03 | -8.6901E-04 | 7.5588E-04 | 0 |
| 10 | -2440000000 | -5.7928E-03 | -5.335E-04 | 5.1064E-05 | 0 |
| 12 | -1.0895 | -4.5642E-04 | 1.0424E-04 | 0 | 0 |
| 13 | -1.2883 | 1.0364E-02 | 1.369E-04 | -1.9207E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7016 | mm | 0.0188 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.8634 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.31 deg, position 1 | 2.9 | mm | 0.058 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.8998 | mm | 0.0316 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.5425 | mm | 0.00617 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13.3996 | mm | 0.0536 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.843 | mm | 0.0114 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

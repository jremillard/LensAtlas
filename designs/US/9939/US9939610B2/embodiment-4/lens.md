# Wide-angle lens, 5 elements, 1.963 mm, f/2.04

- lens: US9939610B2/embodiment-4
- source: US9939610B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.963
- f_number: 2.04
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 5 elements and 5 aspheric surfaces. The
focal length is 1.963 mm at f/2.04, with a half field of 72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.5168 / 64.2 | element 1 |
| 2 | 3.6912 | 0.83 | air |  |
| 3 | 3.5217 | 0.7 | 1.5336 / 56.2 | element 2, asphere |
| 4 | 1.3395 | 1.7089 | air | asphere |
| 5 | 33.8642 | 1.5269 | 2.1478 / 17.3 | element 3 |
| 6 | -8.2246 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.2462 | 0.7 | 1.6345 / 23.9 | element 4, asphere |
| 9 | 0.8136 | 2.467 | 1.5336 / 56.2 | element 5, asphere |
| 10 | -2.2971 | 3.161 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.14487 | -8.6724E-03 | -8.49187E-04 | 7.91269E-05 | 0 | 0 |
| 4 | -0.629566 | -7.68335E-03 | -2.76426E-03 | -1.23578E-03 | 0 | 0 |
| 8 | -4.59735 | -6.00827E-03 | 7.30991E-03 | -6.11575E-03 | 2.07527E-03 | 0 |
| 9 | -0.814371 | -1.00995E-01 | -4.57734E-02 | 5.14734E-02 | -2.69037E-02 | 5.08193E-03 |
| 10 | -3.36131 | -1.50857E-02 | 1.89832E-03 | 4.32143E-04 | 1.2288E-05 | -4.31757E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9634 | mm | 0.00785 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.0 deg | 2.2352 | mm | 0.0447 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

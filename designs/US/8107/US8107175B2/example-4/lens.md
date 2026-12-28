# Camera lens, 5 elements, 18.707 mm, f/2.85

- lens: US8107175B2/example-4
- source: US8107175B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.707
- f_number: 2.85
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for manufacturing wide-angle lens". It has 5 elements and 2 aspheric surfaces. The focal length is
18.707 mm at f/2.85, with a half field of 38.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.9517 | 1.6 | 1.58313 / 59.46 | element 1 |
| 2 | 9.0218 | 14.5343 | air | asphere |
| 3 | 16.5069 | 3.2 | 1.804 / 46.58 | element 2 |
| 4 | -192.1907 | 3.8579 | air |  |
| 5 | infinity | 2.8 | air | stop |
| 6 | -35.8357 | 1 | 1.6727 / 32.11 | element 3 |
| 7 | 10.0697 | 4.2 | 1.59201 / 67.02 | element 4 |
| 8 | -20.3713 | 6.84247 | air | asphere |
| 9 | 140 | 1.93 | 1.72916 / 54.66 | element 5 |
| 10 | -145.2578 | 18.083688 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.3706 | 1.853E-04 | 2.6838E-07 | 2.0216E-09 | 2.7654E-11 |
| 8 | 0 | 9.7867E-05 | 5.2288E-07 | -1.0625E-08 | 4.2263E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.70706 | mm | 0.0748 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.08349 | mm | 0.0723 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 14.75 | mm | 0.295 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

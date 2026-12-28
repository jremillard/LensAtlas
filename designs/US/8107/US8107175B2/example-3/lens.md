# Camera lens, 5 elements, 18.7 mm, f/2.83

- lens: US8107175B2/example-3
- source: US8107175B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.7
- f_number: 2.83
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for manufacturing wide-angle lens". It has 5 elements and 2 aspheric surfaces. The focal length is
18.7 mm at f/2.83, with a half field of 38.85 degrees.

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
| 1 | 31.2149 | 1.6 | 1.62263 / 58.16 | element 1 |
| 2 | 8.2339 | 13.9292 | air | asphere |
| 3 | 15.7751 | 3 | 1.804 / 46.58 | element 2 |
| 4 | -219.6134 | 3.8908 | air |  |
| 5 | infinity | 2.7 | air | stop |
| 6 | -42.2996 | 1 | 1.68893 / 31.07 | element 3 |
| 7 | 9.6361 | 3.5 | 1.58913 / 61.25 | element 4 |
| 8 | -20.3174 | 8.6025 | air | asphere |
| 9 | 81.0967 | 1.93 | 1.713 / 53.88 | element 5 |
| 10 | -597.7366 | 18.018471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4013 | 1.3658E-05 | 1.6424E-07 | -7.4563E-10 | -2.8154E-12 |
| 8 | 0 | 1.0612E-04 | 2.1756E-07 | 2.7582E-08 | -2.7836E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.70046 | mm | 0.0748 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.01849 | mm | 0.0721 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 14.75 | mm | 0.295 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

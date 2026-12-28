# Camera lens, 5 elements, 18.706 mm, f/2.82

- lens: US8107175B2/example-5
- source: US8107175B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.706
- f_number: 2.82
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for manufacturing wide-angle lens". It has 5 elements and 2 aspheric surfaces. The focal length is
18.706 mm at f/2.82, with a half field of 38.85 degrees.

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
| 1 | 31.7878 | 1.5 | 1.59201 / 67.02 | element 1 |
| 2 | 8.4332 | 14.4 | air | asphere |
| 3 | 16.3282 | 3.5 | 1.7725 / 49.61 | element 2 |
| 4 | -183.2536 | 4 | air |  |
| 5 | infinity | 2.7 | air | stop |
| 6 | -53.2817 | 1 | 1.69895 / 30.13 | element 3 |
| 7 | 11.2489 | 3.5 | 1.58913 / 61.25 | element 4 |
| 8 | -20.4074 | 7.05068 | air | asphere |
| 9 | 81.0967 | 1.93 | 1.6968 / 55.53 | element 5 |
| 10 | 884.9269 | 18.57967 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.7965 | 3.0521E-04 | -1.6028E-08 | 2.1372E-09 | 6.3446E-11 |
| 8 | 0 | 1.0364E-04 | 1.3331E-07 | 1.325E-08 | 6.1729E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.70569 | mm | 0.0748 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.57952 | mm | 0.0743 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 14.75 | mm | 0.295 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

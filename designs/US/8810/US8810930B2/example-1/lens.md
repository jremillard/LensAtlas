# Camera lens, 3 elements, 12.615 mm, f/2.5

- lens: US8810930B2/example-1
- source: US8810930B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.615
- f_number: 2.5
- half_field_deg: 13.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Projection lens, optical apparatus including
projection lens, and method for manufacturing projection lens". It has 3 elements and 4 aspheric
surfaces. The focal length is 12.615 mm at f/2.5, with a half field of 13.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.93578 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.12 | air | stop |
| 2 | 13.49904 | 4.34 | 1.5286 / 55.88 | element 1, asphere |
| 3 | -5.27552 | 1.15 | air | asphere |
| 4 | -3.09327 | 3.5 | 1.61787 / 24.59 | element 2, asphere |
| 5 | -5.67922 | 0.8155 | air | asphere |
| 6 | 27.96885 | 10.78 | 1.5286 / 55.88 | element 3 |
| 7 | infinity | 1 | air |  |
| 8 | infinity | 0.65 | 1.506872 / 65.11 |  |
| 9 | infinity | 0.7279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -6.0935 | 2.4885E-05 | 0 |
| 3 | -3.4376 | -9.4174E-04 | 1.456E-05 |
| 4 | -2.0232 | -6.6352E-04 | 1.3151E-05 |
| 5 | -2.5717 | -3.7032E-05 | -1.8193E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.61476 | mm | 0.0505 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.80005 | mm | 0.0624 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.75861 | mm | 0.182 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 52.91119 | mm | 0.423 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

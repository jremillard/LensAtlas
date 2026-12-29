# Camera lens, 5 elements, 4.47 mm

- lens: US8670192B2/example-1
- source: US8670192B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.47
- f_number: 1.8
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.47 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.6041 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2661 | 2.2234 | air |  |
| 3 | 7.8971 | 3.4858 | 1.804 / 46.6 | element 2 |
| 4 | -6.5645 | 0.6124 | air |  |
| 5 | infinity | 1.8245 | air | stop |
| 6 | -2.9893 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.4986 | 0.15 | air | asphere |
| 8 | 4.5835 | 1.7131 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.2992 | 0.2 | air | asphere |
| 10 | 6.2366 | 1.6 | 1.53389 / 56 | element 5, asphere |
| 11 | -17.0323 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.3029384E-03 | -6.761071E-04 | -3.9816903E-04 | -3.1362386E-05 | 4.1906724E-05 | 2.3912007E-05 | -3.5945129E-05 |
| 7 | -1 | -1.0985436E-03 | -1.4718811E-03 | -2.3103272E-04 | 8.436362E-05 | 4.6978272E-06 | -1.9943087E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -3.1688661E-04 | 3.5297098E-03 | 2.6904688E-05 | -4.8694885E-05 | -1.837846E-05 | -2.0745673E-07 | -1.399764E-05 |
| 9 | -6.247 | -3.4650517E-03 | -4.783712E-04 | 7.5059457E-06 | 2.8582122E-04 | 6.2949307E-05 | 4.394002E-05 | 0 |
| 10 | -1 | -2.7878716E-03 | -2.0819553E-04 | -3.7951051E-06 | 1.5983528E-06 | 3.2284896E-05 | 3.8972381E-05 | 0 |
| 11 | -1 | 1.7245646E-03 | 1.469969E-04 | -1.0376951E-04 | -9.2806379E-05 | 1.3937354E-05 | 7.0946002E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -3.3457344E-06 |
| 7 | -1.4400348E-05 |
| 8 | 7.0681945E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

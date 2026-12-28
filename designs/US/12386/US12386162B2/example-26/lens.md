# Camera lens, 13 elements, 51.6 mm, f/1.44

- lens: US12386162B2/example-26
- source: US12386162B2
- example: Example 26, TABLE-US-00026 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.44
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 5 aspheric surfaces. The focal length is 51.6
mm at f/1.44, with a half field of 22.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -171.72474 | 2 | 1.62588 / 35.7 | element 1 |
| 2 | 35.44631 | 5.392 | 1.94594 / 18 | element 2 |
| 3 | 74.33039 | 6.97 | air |  |
| 4 | -53.50931 | 3.61 | 1.7552 / 27.6 | element 3 |
| 5 | 91.70821 | 0.2 | air |  |
| 6 | 74.06522 | 7.512 | 1.90265 / 35.7 | element 4 |
| 7 | -104.97613 | 0.1 | air |  |
| 8 | 56.97323 | 7.742 | 1.85135 / 40.1 | element 5, asphere |
| 9 | -173.82221 | 0.2 | air | asphere |
| 10 | 38.89486 | 12.894 | 1.59319 / 67.9 | element 6 |
| 11 | -34.37837 | 1.5 | 1.74077 / 27.7 | element 7 |
| 12 | 37.65571 | 4.597 | air |  |
| 13 | infinity | 13.416 | air | stop |
| 14 | -22.59808 | 1.1 | 1.64769 / 33.7 | element 8 |
| 15 | -145.29857 | 1.447 | air |  |
| 16 | 85.83165 | 6.797 | 1.77377 / 47.2 | element 9, asphere |
| 17 | -32.92442 | 1 | air | asphere |
| 18 | -62.36306 | 6.4 | 1.49782 / 82.6 | element 10 |
| 19 | -26.53221 | 2.5 | air |  |
| 20 | -15532.876 | 5.451 | 1.94594 / 18 | element 11 |
| 21 | -42.26207 | 4.169 | 1.7552 / 27.6 | element 12 |
| 22 | 1509.2176 | 3.688 | air |  |
| 23 | -47.39475 | 1.9 | 1.88202 / 37.2 | element 13, asphere |
| 24 | infinity | 10.5 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.10048E-06 | 1.15261E-10 | 4.34134E-12 | -9.02791E-16 |
| 9 | 0 | 2.5348E-06 | -1.36378E-09 | 6.90741E-12 | -6.44423E-15 |
| 16 | 0 | -2.74525E-06 | 1.7116E-08 | -1.40699E-11 | 1.45752E-14 |
| 17 | 0 | 1.20601E-05 | 1.19411E-08 | 3.7442E-11 | -3.48136E-14 |
| 23 | 0 | 1.37602E-06 | -3.97295E-09 | 7.39073E-12 | -9.76367E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00026 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.7 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00026 or the text next to it |
| bf | paraxial focus from surface 24 |  | 13.1 | mm | 0.0524 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus, surface of the back focus.
- BF 13.1 is measured from surface 24, the flat rear face of the last lens; BFa is the same distance
  with the 1.6 filter taken in air.

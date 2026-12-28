# Zoom lens, 10 elements, 5.1 to 47.878 mm, f/2.97 to 5.97

- lens: US8203799B2/example-10
- source: US8203799B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 47.878
- f_number: 2.97 to 5.97
- half_field_deg: 40.8 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 10 elements and 7 aspheric surfaces.
The focal length is 5.1 to 47.878 mm at f/2.97 to 5.97, with a half field of 40.8 to 4.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.10035 | 2.9728 | 40.8 | 0.2478 | 10.66256 | 4.85984 | 2.8 |
| 2 | 14.61391 | 3.9051 | 14.6 | 6.93566 | 3.7426 | 5.00342 | 7.17758 |
| 3 | 47.8779 | 5.97 | 4.6 | 13.13911 | 0.7 | 19.0144 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.7795 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 12.8835 | 3.2 | 1.62263 / 58.16 | element 2 |
| 3 | -585.5536 | d3 | air | asphere |
| 4 | 45.4526 | 0.7 | 2.0033 / 28.27 | element 3 |
| 5 | 5.1171 | 2.2 | air |  |
| 6 | -21.0369 | 0.7 | 1.53071 / 55.69 | element 4, asphere |
| 7 | 6.4036 | 0.7 | 1.7629 / 15.8 | element 5, asphere |
| 8 | 14.2269 | 0.1 | air | asphere |
| 9 | 10.4388 | 1.1 | 1.94595 / 17.98 | element 6 |
| 10 | 17.2045 | d10 | air |  |
| 11 | infinity | -0.3 | air | stop |
| 12 | 4.769 | 1.6 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -13.462 | 0.1 | air | asphere |
| 14 | 4.5093 | 1.25 | 1.6968 / 55.53 | element 8 |
| 15 | 12.8902 | 0.3 | 2.00069 / 25.46 | element 9 |
| 16 | 3.1309 | d16 | air |  |
| 17 | 9.8739 | 1.8284 | 1.53071 / 55.69 | element 10, asphere |
| 18 | 5201.2141 | d18 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.05089 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.3697E-05 | 1.2645E-07 | -3.5001E-09 | 2.7456E-11 |
| 6 | 0 | -1.7319E-04 | -5.0357E-05 | 1.5493E-06 | -4.0112E-08 |
| 7 | 0 | -1.4346E-03 | -1.0891E-04 | 7.1179E-06 | 0 |
| 8 | 0 | -6.3685E-04 | -2.6576E-05 | 5.5023E-07 | 7.3715E-08 |
| 12 | -0.088 | -8.4687E-04 | 1.0696E-05 | -9.726E-06 | 1.6721E-06 |
| 13 | -15.2988 | 1.702E-05 | 2.8245E-05 | -8.9484E-06 | 2.0472E-06 |
| 17 | 0 | -1.4669E-04 | 1.6635E-05 | -3.7257E-07 | 3.3527E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.10035 | mm | 0.0204 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.05089 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 14.61391 | mm | 0.0585 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.6 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 47.8779 | mm | 0.192 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.6 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

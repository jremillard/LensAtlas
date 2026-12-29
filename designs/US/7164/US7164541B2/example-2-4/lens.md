# Zoom lens, 12 elements, 5.8 to 29 mm, f/3.01 to 4.58

- lens: US7164541B2/example-2-4
- source: US7164541B2
- example: Example 2-4, TABLE-US-00035 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 29
- f_number: 3.01 to 4.58
- half_field_deg: 40.16 to 8.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 4 aspheric surfaces. The focal length is 5.8 to 29 mm at f/3.01 to
4.58, with a half field of 40.16 to 8.91 degrees. The table gives 3 positions.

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
- Field: not given for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 3.01 | 40.16 | 1.2 | 21.48 | 8.69 | 2.07 | 1.635958 |
| 2 | 17.4 | 3.69 | not given | 17.54 | 5.14 | 4.6 | 5.23 | 2.573283 |
| 3 | 29 | 4.58 | 8.91 | 21.68 | 1 | 1 | 9.18 | 2.2161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 47.947 | 4 | 1.7725 / 49.62 | element 2 |
| 3 | 777.812 | 0.1 | air |  |
| 4 | 28.848 | 3.43 | 1.62041 / 60.34 | element 3 |
| 5 | 76.889 | d5 | air |  |
| 6 | -482.65 | 1 | 1.72342 / 37.99 | element 4, asphere |
| 7 | 8.112 | 5.7 | air |  |
| 8 | -14.212 | 1.32 | 1.5168 / 64.2 | element 5 |
| 9 | 17.367 | 3.37 | 1.7552 / 27.53 | element 6 |
| 10 | -37.226 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.729 | 3.15 | 1.744 / 44.9 | element 7, asphere |
| 13 | 1830 | 0.15 | air |  |
| 14 | 23.741 | 0.8 | 1.7495 / 35.04 | element 8 |
| 15 | 10.996 | 6 | 1.48749 / 70.44 | element 9 |
| 16 | -11.275 | 0.8 | 1.69895 / 30.05 | element 10 |
| 17 | 11.275 | 0.78 | air |  |
| 18 | 9.792 | 4.5 | 1.60311 / 60.69 | element 11 |
| 19 | -41.24 | d19 | air | asphere |
| 20 | 24.847 | 2 | 1.7552 / 27.53 | element 12, asphere |
| 21 | 30 | 3.16 | air |  |
| 22 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.12716E-05 | -4.73737E-07 | 2.32995E-09 | -6.6229E-12 |
| 12 | 0 | -4.0494E-05 | 1.08387E-07 | 2.10711E-09 | -9.71445E-11 |
| 19 | 0 | 2.66425E-04 | 2.83525E-06 | 6.42161E-09 | 1.40725E-10 |
| 20 | 0 | -5.64236E-05 | -2.46282E-07 | -1.02479E-08 | -1.58903E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 17.4 | mm | 0.0696 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 29 | mm | 0.116 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Aperture: the plots of the patent are labelled with these F-numbers.

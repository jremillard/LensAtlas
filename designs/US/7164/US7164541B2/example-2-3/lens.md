# Zoom lens, 12 elements, 4.95 to 14.85 mm, f/2.97 to 4.13

- lens: US7164541B2/example-2-3
- source: US7164541B2
- example: Example 2-3, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.95 to 14.85
- f_number: 2.97 to 4.13
- half_field_deg: 44.45 to 17.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 4 aspheric surfaces. The focal length is 4.95 to 14.85 mm at
f/2.97 to 4.13, with a half field of 44.45 to 17.07 degrees. The table gives 3 positions.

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
| 1 | 4.95 | 2.97 | 44.45 | 1.2 | 14.83 | 6.5 | 2 | 0.98463 |
| 2 | 9.9 | 3.48 | not given | 11.64 | 4.39 | 3.76 | 4.74 | 0.997123 |
| 3 | 14.85 | 4.13 | 17.07 | 15.03 | 1 | 1 | 7.49 | 1.022479 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 340.249 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 84.506 | 4 | 1.7725 / 49.62 | element 2 |
| 3 | -2061 | 0.1 | air |  |
| 4 | 32.281 | 5.67 | 1.60311 / 60.69 | element 3 |
| 5 | 103 | d5 | air |  |
| 6 | 62.385 | 1 | 1.744 / 44.9 | element 4, asphere |
| 7 | 6.72 | 5.73 | air |  |
| 8 | -14.335 | 2 | 1.60311 / 60.69 | element 5 |
| 9 | 10.105 | 5.07 | 1.7495 / 35.04 | element 6 |
| 10 | -39.048 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.406 | 2.68 | 1.744 / 44.9 | element 7, asphere |
| 13 | 34.332 | 0.36 | air |  |
| 14 | 13.923 | 0.8 | 1.7552 / 27.53 | element 8 |
| 15 | 7.23 | 5 | 1.48749 / 70.44 | element 9 |
| 16 | -9.214 | 0.8 | 1.6727 / 32.17 | element 10 |
| 17 | 28.99 | 0.25 | air |  |
| 18 | 20.97 | 2.2 | 1.60311 / 60.69 | element 11 |
| 19 | -25 | d19 | air | asphere |
| 20 | 34.3 | 2 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 44.91 | 3.16 | air |  |
| 22 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.68143E-05 | -5.7879E-07 | 3.43461E-09 | -1.26775E-11 |
| 12 | 0 | -5.90244E-05 | -2.26307E-08 | 3.99618E-08 | -1.41064E-09 |
| 19 | 0 | 4.1589E-04 | 6.31024E-06 | -1.6099E-07 | 9.6189E-09 |
| 20 | 0 | -4.83239E-05 | 4.24081E-06 | -3.49807E-07 | 8.93436E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.95 | mm | 0.0198 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 9.9 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 14.85 | mm | 0.0594 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- Aperture: the plots of the patent are labelled with these F-numbers.

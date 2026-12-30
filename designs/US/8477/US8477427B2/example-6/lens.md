# Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.45 to 6.12

- lens: US8477427B2/example-6
- source: US8477427B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.45 to 6.12
- half_field_deg: 35.5 to 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped with
zoom lens system and method for zooming zoom lens system". It has 8 elements and 2 aspheric
surfaces. The focal length is 10.25 to 29.3 mm at f/3.45 to 6.12, with a half field of 35.5 to 13.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.45 | 35.5 | 21.28331 | 14.88615 | 0.499832 |
| 2 | 17.3 | 4.43 | 22.05 | 8.56838 | 22.33322 | 0.499654 |
| 3 | 29.3 | 6.12 | 13.4 | 0.99723 | 35.00908 | 0.499164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.9338 | 1 | 1.8061 / 40.4 | element 1 |
| 2 | 9.3127 | 5.5 | air | asphere |
| 3 | 68.3135 | 1 | 1.6968 / 55.5 | element 2 |
| 4 | 19.4424 | 3.7692 | air |  |
| 5 | 20.5521 | 2.2 | 1.84666 / 23.8 | element 3 |
| 6 | 46.8811 | d6 | air |  |
| 7 | 17.0367 | 1.55 | 1.816 / 46.6 | element 4 |
| 8 | 156.4657 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 14.9457 | 2.7457 | 1.755 / 52.3 | element 5 |
| 11 | -38.7806 | 2 | 2.00069 / 25.5 | element 6 |
| 12 | 74.0649 | 2 | air |  |
| 13 | -100 | 1 | 1.883 / 40.8 | element 7 |
| 14 | 7.7525 | 3.8 | 1.497 / 81.5 | element 8 |
| 15 | -19.9443 | d15 | air | asphere |
| 16 | infinity | 3 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7795 | 4.0545E-05 | 1.2006E-06 | -1.4453E-08 | 1.1126E-10 |
| 15 | 1.552 | 1.7384E-04 | 3.5855E-06 | -7.3202E-08 | 1.0582E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

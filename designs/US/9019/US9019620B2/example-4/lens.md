# Zoom lens, 16 elements, 11.201 to 22.497 mm, f/3.58 to 4.61

- lens: US9019620B2/example-4
- source: US9019620B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.201 to 22.497
- f_number: 3.58 to 4.61
- half_field_deg: 51.73 to 32.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image sensing optical device and
digital appliance". It has 16 elements and 4 aspheric surfaces. The focal length is 11.201 to 22.497
mm at f/3.58 to 4.61, with a half field of 51.73 to 32.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 11.201 | 3.58 | 51.734 | 29.079 | 1.5 | 5.955 | 14.793326 |
| 2 | 16.849 | 4.095 | 40.124 | 12.314 | 2.781 | 4.674 | 18.723742 |
| 3 | 22.497 | 4.61 | 32.26 | 4.033 | 3.852 | 3.603 | 22.633639 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.539 | 2.3 | 1.7725 / 49.62 | element 1 |
| 2 | 17.432 | 5.89 | air |  |
| 3 | 32.865 | 1.7 | 1.8086 / 40.42 | element 2, asphere |
| 4 | 15.437 | 10.299 | air | asphere |
| 5 | 22.225 | 7.936 | 1.68893 / 31.16 | element 3 |
| 6 | -35.714 | 0.01 | 1.514 / 42.84 | element 4 |
| 7 | -35.714 | 1.3 | 1.83481 / 42.72 | element 5 |
| 8 | 35.377 | d8 | air |  |
| 9 | infinity | 2.414 | air | stop |
| 10 | 25.549 | 2.082 | 1.84666 / 23.78 | element 6 |
| 11 | -874.195 | 3.34 | air |  |
| 12 | -86.388 | 0.6 | 1.76182 / 26.61 | element 7 |
| 13 | 37.715 | 0.341 | air |  |
| 14 | 14.538 | 3.31 | 1.497 / 81.61 | element 8 |
| 15 | -20.775 | 1.236 | air |  |
| 16 | -14.409 | 0.6 | 1.8061 / 33.27 | element 9 |
| 17 | 24.697 | 0.01 | 1.514 / 42.84 | element 10 |
| 18 | 24.697 | 2.164 | 1.497 / 81.61 | element 11 |
| 19 | -45.395 | 0.437 | air |  |
| 20 | 16.778 | 3.697 | 1.58313 / 59.38 | element 12, asphere |
| 21 | -13.788 | d21 | air | asphere |
| 22 | 48.031 | 0.7 | 1.8042 / 46.5 | element 13 |
| 23 | 12.596 | d23 | air |  |
| 24 | 58.376 | 5.04 | 1.76182 / 26.61 | element 14 |
| 25 | -10.32 | 0.01 | 1.514 / 42.84 | element 15 |
| 26 | -10.32 | 0.899 | 1.91082 / 35.25 | element 16 |
| 27 | 78.612 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.007E-04 | -5.3091E-07 | 7.4399E-10 | 3.1551E-12 | -8.8165E-15 |
| 4 | 0 | 9.0554E-05 | -2.9676E-07 | -6.2614E-09 | 4.7123E-11 | -1.1522E-13 |
| 20 | 0 | -1.2478E-04 | 2.5143E-07 | -5.681E-09 | 4.4664E-11 | 0 |
| 21 | 0 | 9.1867E-05 | -7.4947E-08 | -6.1973E-09 | 8.242E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.201 | mm | 0.0448 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.798 | mm | 0.0592 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 16.849 | mm | 0.0674 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 22.497 | mm | 0.09 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

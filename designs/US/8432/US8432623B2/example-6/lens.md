# Zoom lens, 10 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8432623B2/example-6
- source: US8432623B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 43.66 to 9.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to
6, with a half field of 43.66 to 9.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 43.655 | 15.48 | 2.07 | 2.41 |
| 2 | 10.5 | 5.37 | 20.045 | 5.08 | 7.4 | 2.47 |
| 3 | 23.06 | 6 | 9.125 | 0.15 | 19.22 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.217 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.523 | 1.3 | air | asphere |
| 3 | 10.56 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 30.216 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 5.203 | 1.5 | 1.85135 / 40.1 | element 3, asphere |
| 7 | 17.507 | 0.8 | 1.902 / 25.1 | element 4 |
| 8 | 4.446 | 0.3 | 1.51556 / 37.55 | element 5, asphere |
| 9 | 4.73 | 1.37 | 2.00069 / 25.46 | element 6 |
| 10 | 4.1 | 1.78 | 1.497 / 81.54 | element 7 |
| 11 | -23.372 | 0.5 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -285.731 | 0.6 | 1.883 / 40.76 | element 8 |
| 14 | 10.71 | 2.3 | 1.73077 / 40.5 | element 9 |
| 15 | -10.51 | d15 | air | asphere |
| 16 | -9.8 | 0.85 | 1.5254 / 56 | element 10, asphere |
| 17 | -546.836 | 0.1 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.3026E-04 | -3.47614E-06 | 6.43003E-09 | 0 |
| 2 | -1.019 | 3.44903E-04 | 7.53971E-06 | -2.31782E-07 | 0 |
| 6 | 0 | -1.77953E-04 | 3.19308E-05 | -9.46289E-07 | 0 |
| 8 | 0 | 8.31722E-04 | 2.66723E-04 | 8.90542E-08 | 0 |
| 11 | 0 | 1.69449E-03 | -1.72052E-04 | 3.28635E-05 | 0 |
| 15 | 0 | 1.5E-04 | -3E-06 | 0 | 0 |
| 16 | 0 | -5.71029E-04 | -5.10945E-05 | 1.85733E-06 | 0 |
| 17 | 0 | 1.85833E-04 | -1.66266E-04 | 1.12858E-05 | -2.90326E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.655 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- Surface 5 is a flare stop; the aperture stop is surface 12.

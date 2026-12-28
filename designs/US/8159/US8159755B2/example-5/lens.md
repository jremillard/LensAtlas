# Zoom lens, 7 elements, 4.8 to 23.05 mm, f/3.2 to 6

- lens: US8159755B2/example-5
- source: US8159755B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.05
- f_number: 3.2 to 6
- half_field_deg: 43.45 to 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.8 to 23.05 mm at f/3.2 to 6,
with a half field of 43.45 to 9.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.2 | 43.45 | 15.6 | 3.03 | 2.78 |
| 2 | 9.9 | 4.82 | 21.1 | 5.55 | 8.07 | 2.9 |
| 3 | 23.05 | 6 | 9.05 | 0.15 | 21.45 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.816 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.982 | 1.3 | air | asphere |
| 3 | 11.559 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 41.025 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 4.671 | 1.7 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -65.725 | 0.1 | air | asphere |
| 8 | 46.2 | 1.4 | 2.00069 / 25.46 | element 4 |
| 9 | 3.792 | 0.4 | air |  |
| 10 | 6.341 | 1.3 | 1.497 / 81.54 | element 5 |
| 11 | -16.835 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -47.748 | 1.5 | 1.8208 / 42.71 | element 6, asphere |
| 14 | -12.377 | d14 | air | asphere |
| 15 | -9.8 | 0.85 | 1.5254 / 56 | element 7, asphere |
| 16 | -17.47 | 0.1 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.21365E-04 | -6.05646E-06 | 3.5095E-08 |
| 2 | 0 | -1.1322E-05 | 1.03773E-06 | -2.8448E-07 |
| 6 | 0 | -6.24213E-04 | 5.54267E-06 | -3.0074E-06 |
| 7 | 0 | 2.84968E-04 | 3.60168E-06 | -1.62987E-06 |
| 13 | 0 | 7.69846E-04 | 1.20785E-05 | 0 |
| 14 | 0 | 1.00811E-03 | 9.29636E-06 | 0 |
| 15 | 0 | 3.48088E-04 | -4.30433E-05 | 0 |
| 16 | 0 | -1.47352E-04 | -2.54103E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.45 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.05 | mm | 0.0922 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- **Doubtful value** `bf_2` (calculated 1.62063): one BF (1.63) printed for all positions; the table
  gives 1.621.
- **Doubtful value** `bf_3` (calculated 1.61345): one BF (1.63) printed for all positions; the table
  gives 1.613.

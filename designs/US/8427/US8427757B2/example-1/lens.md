# Zoom lens, 13 elements, 5.1 to 48.99 mm, f/3.78 to 6.47

- lens: US8427757B2/example-1
- source: US8427757B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.99
- f_number: 3.78 to 6.47
- half_field_deg: 40.92 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 13 elements
and 7 aspheric surfaces. The focal length is 5.1 to 48.99 mm at f/3.78 to 6.47, with a half field of
40.92 to 4.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.78 | 40.925 | 0.74 | 16.65 | 5.09 | 0.41 |
| 2 | 15.33 | 4.03 | 13.395 | 10.54 | 6.85 | 1.68 | 3.82 |
| 3 | 48.99 | 6.47 | 4.26 | 17.23 | 0.16 | -0.002 | 5.498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.401 | 0.3 | 2.00069 / 25.46 | element 1 |
| 2 | 13.48 | 2.8 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 1232.087 | 1.62 | 1.6935 / 50.81 | element 2, asphere |
| 6 | -22.751 | 0.2 | air | asphere |
| 7 | 18.049 | 3.18 | 1.497 / 81.54 | element 3 |
| 8 | -37.859 | d8 | air |  |
| 9 | -9.26 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 8.56 | 0.4 | air | asphere |
| 11 | 13.967 | 1.76 | 1.94595 / 17.98 | element 5 |
| 12 | -7.799 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 17.106 | d13 | air |  |
| 14 | 9.276 | 1.9 | 1.64 / 60.08 | element 7, asphere |
| 15 | -32.298 | 1.33 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 12.089 | 3.43 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.538 | 0.3 | 1.81474 / 37.03 | element 9 |
| 19 | -9.8 | d19 | air |  |
| 20 | 6676.747 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.278 | 1.97 | 1.48749 / 70.23 | element 11 |
| 22 | 86.346 | 8.45 | air |  |
| 23 | 27545.921 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 11.263 | 2.22 | 2.00178 / 19.32 | element 13 |
| 25 | -27.676 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.55193E-05 | 2.1297E-07 | -5.68692E-09 | 3.58892E-11 |
| 6 | 0 | -4.03682E-05 | 8.17547E-08 | -4.79231E-09 | 1.91112E-11 |
| 9 | 0.022 | -1.54045E-05 | 8.5792E-05 | -5.27561E-06 | 1.28547E-07 |
| 10 | 0 | -8.97191E-04 | 9.33285E-05 | -5.04541E-06 | 1.21119E-07 |
| 14 | -0.21 | -1.77237E-04 | -1.84408E-06 | 1.91057E-07 | -2.01819E-09 |
| 15 | -0.75 | 2.90516E-06 | -7.58964E-07 | 1.91447E-07 | -2.60774E-09 |
| 17 | -0.069 | -2.78165E-04 | 3.98997E-06 | 2.69493E-07 | 1.14659E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 15.33 | mm | 0.0613 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.00766 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 48.99 | mm | 0.196 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.0245 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08427757-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.323434), `bf_2`
  (calculated 0.783787), `bf_3` (calculated 0.241372). A number in the table or the printed value
  may be misprinted, or it is rounded differently.

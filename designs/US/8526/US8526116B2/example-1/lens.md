# Zoom lens, 11 elements, 4.94 to 47.75 mm, f/3.99 to 6.8

- lens: US8526116B2/example-1
- source: US8526116B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.94 to 47.75
- f_number: 3.99 to 6.8
- half_field_deg: 40.88 to 4.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 11 elements and 9 aspheric surfaces. The focal length is
4.94 to 47.75 mm at f/3.99 to 6.8, with a half field of 40.88 to 4.74 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | s14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.94 | 3.99 | 40.88 | 0.5 | 19.47 | 13.17 | 9.68 | 1.11 |
| 2 | 14.32 | 6.39 | 15.36 | 5.92 | 8.95 | 7.75 | 12.49 | 3.41 |
| 3 | 47.75 | 6.8 | 4.74 | 12.9 | 1.7 | 0.78 | 5.33 | 10.83 |

The spaces d change between the positions. Their numbers are those of the surface before them. s14 is
the part of d14 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.646 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 25.525 | 1.38 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 30.399 | 2.41 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -19.351 | 0.2 | air | asphere |
| 7 | 13.699 | 2.37 | 1.497 / 81.61 | element 3 |
| 8 | -101.298 | d8 | air |  |
| 9 | 23.42 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 3.9 | 2.61 | air | asphere |
| 11 | -6.136 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -10.96 | 0.2 | air |  |
| 13 | 21.168 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -33.044 | d14 | air |  |
| 15 | 6.156 | 2.28 | 1.58313 / 59.38 | element 7, asphere |
| 16 | -160 | 2.2 | air | asphere |
| 17 | 26.793 | 0.4 | 1.91082 / 35.25 | element 8 |
| 18 | 4.533 | 2.5 | 1.4971 / 81.56 | element 9 |
| 19 | -14.522 | d19 | air | asphere |
| 20 | -9.613 | 0.4 | 1.883 / 40.76 | element 10 |
| 21 | 154.684 | d21 | air |  |
| 22 | 20 | 2.03 | 1.53071 / 55.69 | element 11, asphere |
| 23 | -10.075 | 0.6 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.77447E-05 | 1.19932E-07 | -4.22253E-09 | 0 |
| 6 | 0 | -2.44399E-05 | 1.40843E-08 | -4.6664E-09 | 0 |
| 9 | 0 | -5.2916E-04 | 6.90232E-06 | 7.8976E-08 | 0 |
| 10 | 0 | -1.6356E-03 | -8.13594E-05 | 1.38576E-06 | -4.45546E-07 |
| 15 | 0 | -3.32461E-04 | -1.0306E-05 | -1.5125E-07 | 0 |
| 16 | 0 | 5.59151E-05 | -1.14432E-05 | 2.3568E-07 | 0 |
| 19 | 0 | 2.8693E-04 | 8.49386E-06 | -1.19082E-07 | 0 |
| 22 | 0 | -1.51026E-05 | 1.42653E-05 | -5.78961E-07 | -1.52863E-08 |
| 23 | 0 | 1.18036E-03 | -4.25065E-05 | 1.45214E-06 | -4.58349E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.94 | mm | 0.0198 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 14.32 | mm | 0.0573 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.00716 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 47.75 | mm | 0.191 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.0239 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08526116-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.333108), `bf_2`
  (calculated 0.318857). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
- The patent has the stop as a surface of its own in the space behind surface 14: 13.17, 7.75 and
  0.78 behind surface 14 at the three positions.

# Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.96

- lens: US8390937B2/example-4
- source: US8390937B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.004 to 32.883
- f_number: 3.65 to 5.96
- half_field_deg: 31.95 to 6.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus and method for
manufacturing zoom lens". It has 9 elements and 3 aspheric surfaces. The focal length is 7.004 to
32.883 mm at f/3.65 to 5.96, with a half field of 31.95 to 6.75 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.004 | 3.65 | 31.95 | 1.2 | 18.18384 | 5.19542 | 2.63847 | 0.616752 |
| 2 | 14 | 4.26 | 15.85 | 6.65747 | 8.93704 | 6.88247 | 4.13847 | 0.599671 |
| 3 | 32.883 | 5.96 | 6.75 | 11.12631 | 2 | 15.66922 | 3.13847 | 0.582468 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7774 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 14.8285 | 3.5 | 1.64 / 60.2 | element 2 |
| 3 | 327.5331 | d3 | air |  |
| 4 | 207.8041 | 1 | 1.8061 / 40.88 | element 3 |
| 5 | 6.6834 | 2.8 | air | asphere |
| 6 | -23.8292 | 0.7 | 1.754998 / 52.32 | element 4 |
| 7 | 30.7044 | 0.2 | air |  |
| 8 | 13.8862 | 1.8 | 1.808095 / 22.76 | element 5 |
| 9 | -571.0644 | d9 | air |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 9.4106 | 1.7 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -17.536 | 0.2 | air |  |
| 13 | 6.5909 | 2.7 | 1.49782 / 82.52 | element 7 |
| 14 | 33.7951 | 1.2 | 1.795041 / 28.69 | element 8 |
| 15 | 4.639 | 1 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 10.8254 | 1.7 | 1.51633 / 64.06 | element 9, asphere |
| 18 | 77.6555 | d18 | air |  |
| 19 | infinity | 0.553 | 1.54437 / 70.51 |  |
| 20 | infinity | 0.513 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.6659 | 1.1146E-03 | -7.407E-06 | 2.7937E-07 | -8.4053E-10 |
| 11 | -0.5839 | -2.2162E-04 | 1.0768E-05 | -2.1004E-06 | 1.3916E-07 |
| 17 | 3.9697 | -4.9378E-04 | -1.5046E-05 | 5.7309E-07 | -5.2259E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.004 | mm | 0.028 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 32.883 | mm | 0.132 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.61701 | mm | 0.00247 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.60001 | mm | 0.0024 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.583 | mm | 0.00233 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Space d3: for positions 2 and 3 the patent prints 6.44583 and 11.21094, the numbers of example 3.
  The printed total lengths (49.68146 and 54.983) give 6.65747 and 11.12631. With these the printed
  focal lengths and back focuses follow exactly. The lens uses them.

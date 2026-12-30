# Zoom lens, 13 elements, 39.0114 to 166.6532 mm, f/3.79 to 10

- lens: US5828499A/embodiment-3
- source: US5828499A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.0114 to 166.6532
- f_number: 3.79 to 10
- half_field_deg: 29.44 to 7.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 39.0114 to 166.6532 mm at f/3.79 to 10, with a half field of
29.44 to 7.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.0114 | 3.79 | 29.44 | 2.1462 | 5.1074 | 3.0988 | 18.1796 | 9.8446 |
| 2 | 75.7508 | 6.04 | 15.405 | 12.2941 | 2.8677 | 5.3385 | 10.0287 | 32.4166 |
| 3 | 166.6532 | 10 | 7.2 | 26.1956 | 1.2625 | 6.9437 | 1.8874 | 77.1679 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.1333 | 4.04 | 1.48749 / 70.41 | element 1 |
| 2 | -39.831 | 1.389 | 1.86074 / 23.01 | element 2 |
| 3 | -61.6027 | d3 | air |  |
| 4 | -45.5295 | 1.136 | 1.79668 / 45.47 | element 3 |
| 5 | 18.1545 | 0.884 | air |  |
| 6 | 17.2091 | 3.156 | 1.78472 / 25.8 | element 4 |
| 7 | -113.373 | 1.01 | air |  |
| 8 | -21.4719 | 1.136 | 1.79668 / 45.47 | element 5 |
| 9 | -315.9563 | d9 | air |  |
| 10 | -544.2116 | 2.146 | 1.5168 / 64.1 | element 6 |
| 11 | -20.4659 | d11 | air |  |
| 12 | infinity | 2.273 | air | stop |
| 13 | -42.4553 | 1.263 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.0506 | 0.379 | air |  |
| 15 | 30.7696 | 3.409 | 1.48749 / 70.41 | element 8 |
| 16 | -13.7697 | 1.263 | 1.86074 / 23.01 | element 9 |
| 17 | -22.0259 | 2.02 | air |  |
| 18 | -25.25 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -21.0319 | d19 | air |  |
| 20 | -78.4639 | 3.156 | 1.80458 / 25.5 | element 11 |
| 21 | -23.8209 | 0.253 | air |  |
| 22 | -58.1796 | 1.263 | 1.79668 / 45.47 | element 12 |
| 23 | -233.135 | 4.293 | air |  |
| 24 | -15.9354 | 1.515 | 1.77279 / 49.45 | element 13 |
| 25 | 504.2188 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.8615E-05 | -1.2863E-07 | 1.4575E-09 | -2.2706E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0114 | mm | 0.156 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.8446 | mm | 0.2340684 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 75.7508 | mm | 0.303 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.4166 | mm | 0.4545048 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 166.6532 | mm | 0.667 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 77.1679 | mm | 0.9999192 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints one F-number as "-6.04".
- The radius of surface 6 is printed as 20.9504, the number of embodiment 2. Used here: 17.2091,
  calculated. With this one number all three focal lengths and all three image distances come out as
  printed within 0.002 mm; as printed the focal length would be 64 mm instead of 39.
- The table was read by an AI from the text of the patent and traced before it was taken.

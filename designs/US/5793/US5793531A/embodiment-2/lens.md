# Zoom lens, 17 elements, 51.401 to 96.93 mm, f/4.1

- lens: US5793531A/embodiment-2
- source: US5793531A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.401 to 96.93
- f_number: 4.1
- half_field_deg: 22.4 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 51.401 to 96.93 mm at f/4.1, with a half field of 22.4 to 12.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d20 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.4007 | 4.1 | 22.4 | 23.8208 | 1.8617 | 1.3739 | 17.534 | 38.011002 |
| 2 | 70.0013 | 4.1 | not given | 10.2367 | 11.4118 | 6.3835 | 5.9946 | 48.574245 |
| 3 | 96.9301 | 4.1 | 12.4 | 1 | 1 | 7.2352 | 3.0405 | 70.255808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.7883 | 1.8 | 1.56384 / 60.82 | element 1 |
| 2 | 44.4382 | 4.2467 | air |  |
| 3 | 76.2619 | 7.7875 | 1.80384 / 33.9 | element 2 |
| 4 | -324.1666 | 3.0561 | air |  |
| 5 | 246.0787 | 3.6159 | 1.79668 / 45.42 | element 3 |
| 6 | 33.6151 | 16.3862 | air |  |
| 7 | -37.9973 | 1.8 | 1.48749 / 70.24 | element 4 |
| 8 | -1007.191 | 1.2338 | air |  |
| 9 | 65.0019 | 2.6418 | 1.86074 / 23 | element 5 |
| 10 | 99.1667 | d10 | air |  |
| 11 | 339.241 | 4.0252 | 1.48749 / 70.24 | element 6 |
| 12 | -67.6902 | 0.1 | air |  |
| 13 | 65.37 | 1.8 | 1.80458 / 25.49 | element 7 |
| 14 | 40.8771 | 5.5029 | 1.48749 / 70.24 | element 8 |
| 15 | -234.268 | d15 | air |  |
| 16 | 45.5942 | 10.457 | 1.48749 / 70.24 | element 9 |
| 17 | -39.4738 | 1.8 | 1.80458 / 25.49 | element 10 |
| 18 | 751.2229 | 0.388 | air |  |
| 19 | 82.5743 | 3.601 | 1.58144 / 40.77 | element 11 |
| 20 | -261.3018 | d20 | air |  |
| 21 | infinity | 2 | air | stop |
| 22 | -140.7183 | 3.623 | 1.86074 / 23 | element 12 |
| 23 | -37.0447 | 1.8207 | 1.58913 / 61.18 | element 13 |
| 24 | 34.4894 | 3.1623 | air |  |
| 25 | 48.5305 | 2.0359 | 1.72 / 50.28 | element 14 |
| 26 | 54.9193 | d26 | air |  |
| 27 | -270.2482 | 3.6673 | 1.60311 / 60.67 | element 15 |
| 28 | -54.6303 | 0.1 | air |  |
| 29 | 96.2988 | 4.9876 | 1.60717 / 40.37 | element 16 |
| 30 | -73.5502 | 8.8708 | air |  |
| 31 | -40.3332 | 1.8 | 1.80458 / 25.49 | element 17 |
| 32 | -212.0228 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.4007 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70.0013 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 96.9301 | mm | 0.388 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The heading prints 97.93 mm for the longest focal length, the zoom table 96.9301 mm.

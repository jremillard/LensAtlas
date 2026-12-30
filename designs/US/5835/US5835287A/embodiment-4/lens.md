# Zoom lens, 4 elements, 31.968 to 48.866 mm, f/7.7 to 9.5

- lens: US5835287A/embodiment-4
- source: US5835287A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.968 to 48.866
- f_number: 7.7 to 9.5
- half_field_deg: 35.41 to 23.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 4
elements and 2 aspheric surfaces. The focal length is 31.968 to 48.866 mm at f/7.7 to 9.5, with a
half field of 35.41 to 23.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 31.968 | 7.7 | 35.405 | 20.942 | 12.637 | 31.31601 |
| 2 | 41.358 | 8.6 | 27.365 | 13.107 | 5.693 | 38.234191 |
| 3 | 48.866 | 9.5 | 23.42 | 9.391 | 0.708 | 43.197928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.4915 | 1.507 | 1.618 / 63.38 | element 1 |
| 2 | 37.3001 | d2 | air |  |
| 3 | 31.3519 | 2.512 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -112.6607 | 1.256 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 13.9286 | 5.023 | 1.48749 / 70.41 | element 3 |
| 7 | 94.9568 | 4.735 | air |  |
| 8 | 43.4515 | 1.633 | 1.58518 / 30.24 | element 4, asphere |
| 9 | 17.2904 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.35909E-05 | 7.80273E-06 | -5.37476E-07 | 1.26136E-08 |
| 8 | 0 | -1.05993E-04 | 2.31902E-07 | -1.16653E-08 | 5.8436E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.968 | mm | 0.128 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.318 | mm | 0.125 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 41.358 | mm | 0.165 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.236 | mm | 0.153 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 48.866 | mm | 0.195 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.2 | mm | 0.173 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the aspheric term A8 of surface 8 is -1.16653E-08, not -1.16653E-09; the
  power of ten is wrong in the patent. Traced with TrueRay, the light spots from the middle to the
  edge of the field are now at position 1 16, 21, 27, 32; at position 2 21, 15, 14, 27; at position
  3 25, 14, 15, 25 micrometers (rms radius); with the printed value they are 16, 55, 280, 1783; 21,
  18, 60, 284; 25, 14, 23, 60. No other single wrong digit, sign or power of ten in the table does
  as well, and the printed focal lengths don't depend on this value.

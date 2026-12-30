# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.86 to 6.01

- lens: US7907354B2/embodiment-1
- source: US7907354B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 2.86 to 6.01
- half_field_deg: 40.34 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 15
elements and 3 aspheric surfaces. The focal length is 10.51 to 107.09 mm at f/2.86 to 6.01, with a
half field of 40.34 to 4.43 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 2.86 | 40.345 | 1.3 | 19.9859 | 4.2961 | 3.5062 | 0.507555 |
| 2 | 29.02 | 4.17 | 15.79 | 13.7229 | 8.627 | 2.3545 | 19.6621 | 0.516176 |
| 3 | 70 | 5.37 | 6.72 | 28.1433 | 3.7287 | 1.3526 | 33.1096 | 0.527189 |
| 4 | 107.09 | 6.01 | 4.435 | 33.1977 | 1.3 | 0.8 | 40.3197 | 0.537384 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.3307 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 44.0048 | 4.55 | 1.497 / 81.54 | element 2 |
| 3 | -232.1284 | 0.5 | air |  |
| 4 | 48.2423 | 2.67 | 1.64 / 60.08 | element 3 |
| 5 | 139.7572 | d5 | air |  |
| 6 | 600 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 11.9202 | 3.3 | air | asphere |
| 8 | -45.1215 | 0.85 | 1.7725 / 49.6 | element 5 |
| 9 | 24.1233 | 0.1 | air |  |
| 10 | 20.7444 | 3.32 | 1.84666 / 23.78 | element 6 |
| 11 | -28.3936 | 0.45 | air |  |
| 12 | -21.5377 | 0.85 | 1.741 / 52.64 | element 7 |
| 13 | 90.1818 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 15.9769 | 2.39 | 1.603 / 65.44 | element 8 |
| 16 | -43.6818 | 0.1 | air |  |
| 17 | 19.9575 | 2.48 | 1.497 / 81.54 | element 9 |
| 18 | -20.6511 | 1.41 | 1.883 / 40.76 | element 10 |
| 19 | 32.4381 | 2.59 | air |  |
| 20 | -9.3107 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -11.9161 | d21 | air | asphere |
| 22 | 20.8142 | 3.48 | 1.61881 / 63.85 | element 12 |
| 23 | -21.5704 | 0.5 | air | asphere |
| 24 | 19.8759 | 3.29 | 1.603 / 65.44 | element 13 |
| 25 | -20.4108 | 1.33 | 1.7725 / 49.6 | element 14 |
| 26 | 13.5829 | d26 | air |  |
| 27 | 32.197 | 2.02 | 1.497 / 81.54 | element 15 |
| 28 | 89.524 | 8.53 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.3973 | -4.8418E-05 | -5.5604E-07 | 9.2367E-09 | -9.6754E-11 |
| 21 | -1.3804 | -1.635E-04 | -1.119E-06 | 2.4626E-10 | -6.2008E-11 |
| 23 | -1.1081 | 1.2594E-04 | 3.237E-07 | -9.0372E-09 | 7.219E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 29.02 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5001 | mm | 0.0145 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5001 | mm | 0.035 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.5001 | mm | 0.0535 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 0.516176). The
  patent means something else, or the number was misread.

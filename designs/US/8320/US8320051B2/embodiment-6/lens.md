# Zoom lens, 10 elements, 6.504 to 24.522 mm, f/3.64 to 6.11

- lens: US8320051B2/embodiment-6
- source: US8320051B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.504 to 24.522
- f_number: 3.64 to 6.11
- half_field_deg: 33.96 to 8.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 7 aspheric surfaces. The focal length is 6.504 to 24.522 mm at f/3.64 to
6.11, with a half field of 33.96 to 8.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5036 | 3.64295 | 33.958 | 0.5 | 8.4203 | 5.6166 | 2.1535 | 2.606993 |
| 2 | 12.6267 | 4.09733 | 16.979 | 4.7555 | 4.1648 | 3.6687 | 4.1014 | 2.648001 |
| 3 | 24.5219 | 6.11128 | 8.4895 | 8.0966 | 0.8236 | 1.8461 | 5.924 | 2.65206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.0641 | 0.3 | 1.92286 / 20.9 | element 1 |
| 2 | 10.8198 | 1.951 | air |  |
| 3 | infinity | 8.599 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 10.9149 | 2.6355 | 1.58332 / 59.1 | element 2, asphere |
| 6 | -17.8819 | d6 | air | asphere |
| 7 | -26.1204 | 0.3 | 1.91082 / 35.2 | element 3 |
| 8 | 8.6574 | 0.9583 | air |  |
| 9 | -18.1884 | 0.3 | 1.72 / 50.3 | element 4 |
| 10 | 8.8924 | 1.0217 | 1.94595 / 18 | element 5 |
| 11 | 54.2438 | d11 | air |  |
| 12 | 8.0228 | 1.2 | 1.5441 / 56.1 | element 6, asphere |
| 13 | 49.7917 | 0.7 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 5.8021 | 2.9726 | 1.497 / 81.6 | element 7 |
| 16 | -19.7969 | 0.6255 | air |  |
| 17 | 15.6567 | 0.5 | 1.634 / 23.9 | element 8, asphere |
| 18 | 8.7503 | d18 | air | asphere |
| 19 | -18.2216 | 0.4 | 1.92286 / 20.9 | element 9 |
| 20 | 18.7996 | 2.4255 | air |  |
| 21 | 8.7716 | 1.3961 | 1.5441 / 56.1 | element 10, asphere |
| 22 | 39.0194 | 3.8501 | air | asphere |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.65904E-04 | 4.25212E-06 | -1.67809E-07 | 2.80373E-09 | 0 |
| 6 | 0 | -2.43425E-05 | 6.01483E-06 | -2.27454E-07 | 3.9478E-09 | 0 |
| 12 | -1.82624 | 2.60376E-04 | -4.56076E-05 | 9.52057E-06 | -9.05434E-07 | 3.09544E-08 |
| 17 | 0 | -1.62015E-03 | 1.54323E-04 | -1.95751E-05 | 5.52127E-07 | 0 |
| 18 | 0 | -2.03161E-04 | 2.38466E-04 | -1.88715E-05 | 3.68843E-07 | 0 |
| 21 | 0 | -2.22757E-03 | 1.29905E-04 | -6.96293E-06 | 9.10363E-08 | 0 |
| 22 | 0 | -2.50313E-03 | 1.46871E-04 | -8.053E-06 | 1.36781E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5036 | mm | 0.026 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.6072 | mm | 0.0104 | printed | lens table of Embodiment 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.958 deg, position 1 | 3.8 | mm | 0.076 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 12.6267 | mm | 0.0505 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.6483 | mm | 0.0106 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 24.5219 | mm | 0.0981 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.65249 | mm | 0.0123 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

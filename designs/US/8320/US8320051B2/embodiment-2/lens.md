# Zoom lens, 10 elements, 6.505 to 24.54 mm, f/3.64 to 6.12

- lens: US8320051B2/embodiment-2
- source: US8320051B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.505 to 24.54
- f_number: 3.64 to 6.12
- half_field_deg: 33.76 to 8.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 7 aspheric surfaces. The focal length is 6.505 to 24.54 mm at f/3.64 to 6.12,
with a half field of 33.76 to 8.44 degrees. The table gives 3 positions.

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
| 1 | 6.5049 | 3.6426 | 33.755 | 0.5 | 8.0252 | 6.1668 | 1.6147 | 2.652943 |
| 2 | 12.6309 | 4.09772 | 16.8775 | 4.6252 | 3.9 | 3.9649 | 3.8166 | 2.626741 |
| 3 | 24.54 | 6.11547 | 8.43875 | 7.7435 | 0.7816 | 1.7902 | 5.9914 | 2.669149 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.5878 | 0.52 | 1.92286 / 20.9 | element 1 |
| 2 | 12.2104 | 1.7336 | air |  |
| 3 | infinity | 8.5964 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 10.3013 | 2.6264 | 1.58332 / 59.1 | element 2, asphere |
| 6 | -18.8222 | d6 | air | asphere |
| 7 | -50.7841 | 0.4 | 1.91082 / 35.2 | element 3 |
| 8 | 7.6681 | 1.1309 | air |  |
| 9 | -10.6741 | 0.4 | 1.755 / 52.3 | element 4 |
| 10 | 12.6193 | 0.9971 | 1.94595 / 18 | element 5 |
| 11 | -99.3063 | d11 | air |  |
| 12 | 9.7224 | 1.2 | 1.5441 / 56.1 | element 6, asphere |
| 13 | -67.3974 | 0.7 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 5.7368 | 3.0512 | 1.497 / 81.6 | element 7 |
| 16 | -19.431 | 0.8331 | air |  |
| 17 | -54.3873 | 0.6 | 1.6074 / 27 | element 8, asphere |
| 18 | 22.1781 | d18 | air | asphere |
| 19 | 455.2265 | 0.4 | 1.92286 / 20.9 | element 9 |
| 20 | 8.0012 | 2.6881 | air |  |
| 21 | 8.2401 | 1.6138 | 1.5441 / 56.1 | element 10, asphere |
| 22 | 161.9223 | 3.7514 | air | asphere |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.87045E-04 | 4.59316E-06 | -2.3258E-07 | 4.3531E-09 | 0 |
| 6 | 0 | -2.08307E-05 | 6.24682E-06 | -2.86925E-07 | 5.70515E-09 | 0 |
| 12 | -2.46163 | 1.85901E-04 | -3.52144E-05 | 8.4681E-06 | -8.70148E-07 | 3.09544E-08 |
| 17 | 0 | -1.64196E-03 | 2.07706E-04 | -1.64984E-05 | 4.12615E-07 | 0 |
| 18 | 0 | -1.20394E-04 | 2.71174E-04 | -1.52348E-05 | 3.1984E-07 | 0 |
| 21 | 0 | -1.42694E-03 | 6.70968E-05 | -4.61407E-06 | 1.3599E-07 | 0 |
| 22 | 0 | -1.731E-03 | 9.74237E-05 | -6.52469E-06 | 1.86747E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5049 | mm | 0.026 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.65317 | mm | 0.0106 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.755 deg, position 1 | 3.8 | mm | 0.076 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.6309 | mm | 0.0505 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.62712 | mm | 0.0105 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 24.54 | mm | 0.0982 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.66976 | mm | 0.0123 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

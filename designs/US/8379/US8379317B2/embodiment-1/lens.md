# Zoom lens, 11 elements, 4.787 to 21.742 mm, f/2.4 to 4.84

- lens: US8379317B2/embodiment-1
- source: US8379317B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.787 to 21.742
- f_number: 2.4 to 4.84
- half_field_deg: 41.02 to 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.787 to 21.742 mm at f/2.4 to 4.84,
with a half field of 41.02 to 10.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7866 | 2.40244 | 41.025 | 0.2508 | 22.1323 | 2.6591 | 3.881035 |
| 2 | 10.0154 | 3.16366 | 20.5125 | 3.0722 | 7.7832 | 6.3293 | 5.016496 |
| 3 | 21.7424 | 4.84039 | 10.2562 | 5.8028 | 0.5039 | 16.6663 | 5.178561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.07 | 2.429 | 1.86746 / 41.6 | element 1 |
| 2 | -171.162 | d2 | air |  |
| 3 | -145.351 | 0.4 | 1.79796 / 30 | element 2 |
| 4 | 11.487 | 2.39 | air |  |
| 5 | 78.378 | 0.5 | 1.69384 / 53.1 | element 3, asphere |
| 6 | 8.104 | 1.549 | air | asphere |
| 7 | 10.908 | 1.614 | 1.99 / 19 | element 4 |
| 8 | 21.165 | d8 | air |  |
| 9 | 6.607 | 1.729 | 1.88312 / 40.7 | element 5 |
| 10 | 49.036 | 0.15 | air |  |
| 11 | 6.552 | 1.622 | 1.772 / 50 | element 6, asphere |
| 12 | -26.734 | 0.008 | 1.56732 / 42.8 | element 7 |
| 13 | -26.734 | 0.3 | 1.91193 / 25.9 | element 8 |
| 14 | 4.004 | 1.444 | air |  |
| 15 | infinity | 2.834 | air | stop |
| 16 | -4.725 | 0.4 | 1.487 / 82 | element 9 |
| 17 | -6.853 | 0.1 | air |  |
| 18 | 32.395 | 1.115 | 1.48778 / 81.8 | element 10 |
| 19 | -9.163 | d19 | air |  |
| 20 | 10.764 | 1.276 | 1.59684 / 46.7 | element 11 |
| 21 | 37.041 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 4.81915 | -1.40483E-04 | 2.44424E-06 | 2.91612E-08 | -5.16642E-10 |
| 6 | 0 | -2.07167E-04 | -2.33689E-06 | 2.03945E-07 | -3.22758E-09 |
| 11 | 0 | -3.449E-04 | -7.00104E-06 | -2.70187E-06 | 1.79925E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7866 | mm | 0.0191 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.88128 | mm | 0.0155 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.025 deg, position 1 | 3.56 | mm | 0.0712 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.0154 | mm | 0.0401 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.01692 | mm | 0.0201 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 21.7424 | mm | 0.087 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.17959 | mm | 0.0207 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

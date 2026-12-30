# Zoom lens, 12 elements, 5.461 to 25.556 mm, f/2.5 to 4.64

- lens: US8379317B2/embodiment-6
- source: US8379317B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.461 to 25.556
- f_number: 2.5 to 4.64
- half_field_deg: 36.98 to 9.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 5 aspheric surfaces. The focal length is 5.461 to 25.556 mm at f/2.5 to 4.64,
with a half field of 36.98 to 9.24 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.4611 | 2.50283 | 36.9762 | 0.2508 | 22.0066 | 2.6822 | 2.7794 | 5.692636 |
| 2 | 11.0999 | 3.14065 | 18.4881 | 3.6323 | 9.2968 | 6.9034 | 2.7592 | 6.041702 |
| 3 | 25.5564 | 4.63821 | 9.24405 | 6.4315 | 0.5008 | 17.7393 | 2.4089 | 5.860562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.769 | 2.691 | 1.70196 / 55.4 | element 1 |
| 2 | 760.725 | d2 | air |  |
| 3 | 398.941 | 0.4 | 1.68301 / 56.7 | element 2 |
| 4 | 7.959 | 3.359 | air |  |
| 5 | -143.976 | 0.5 | 1.69384 / 53.1 | element 3, asphere |
| 6 | 13.388 | 1.555 | air | asphere |
| 7 | 12.303 | 1.041 | 1.99 / 19 | element 4 |
| 8 | 19.966 | d8 | air |  |
| 9 | 8.796 | 1.633 | 1.90935 / 24 | element 5 |
| 10 | 154.408 | 0.15 | air |  |
| 11 | 8.934 | 1.635 | 1.772 / 50 | element 6, asphere |
| 12 | -18.797 | 0.008 | 1.56732 / 42.8 | element 7 |
| 13 | -18.797 | 0.3 | 1.91586 / 20.2 | element 8 |
| 14 | 5.664 | 1.43 | air |  |
| 15 | infinity | 1.731 | air | stop |
| 16 | -6.873 | 0.4 | 1.54515 / 52.9 | element 9, asphere |
| 17 | -12.321 | 0.1 | air | asphere |
| 18 | 38.393 | 1.513 | 1.52453 / 75.5 | element 10 |
| 19 | -8.569 | d19 | air |  |
| 20 | -97.968 | 0.5 | 1.52501 / 70.3 | element 11 |
| 21 | 20.262 | d21 | air |  |
| 22 | 11.299 | 1.587 | 1.90813 / 31.5 | element 12 |
| 23 | 70.368 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 4.81915 | -1.21714E-04 | 1.78239E-06 | 4.64027E-08 | -8.88492E-10 |
| 6 | 0 | -1.00118E-04 | 2.42593E-07 | 1.17142E-07 | -1.80097E-09 |
| 11 | 0 | -1.35671E-04 | 1.43215E-06 | -9.27794E-07 | 4.72578E-08 |
| 16 | 0 | 6.27422E-04 | -1.83309E-05 | 0 | 0 |
| 17 | 0 | 7.45076E-04 | -1.48304E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4611 | mm | 0.0218 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.6928 | mm | 0.0228 | printed | lens table of Embodiment 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.9762 deg, position 1 | 3.56 | mm | 0.0712 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 11.0999 | mm | 0.0444 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.04192 | mm | 0.0242 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 25.5564 | mm | 0.102 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.86093 | mm | 0.0234 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

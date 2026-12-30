# Wide-angle lens, 11 elements, 18.5 mm, f/3.5

- lens: US6687061B2/embodiment-5
- source: US6687061B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.5
- f_number: 3.5
- half_field_deg: 50.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 11 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/3.5, with a half field of 50.3 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 2.029 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d13 |
|---|---|---|---|
| 1 | infinity | 11.008 | 5.129 |
| 2 | 162.54 | 11.88 | 4.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.837 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 15.535 | 5.71 | air |  |
| 3 | 29.104 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 13.057 | 4.791 | air | asphere |
| 5 | 36.364 | 3.365 | 1.64769 / 33.8 | element 3 |
| 6 | 858.474 | 0.2 | air |  |
| 7 | 60.861 | 1.3 | 1.72916 / 54.7 | element 4 |
| 8 | 16.808 | d8 | air |  |
| 9 | 29.511 | 7 | 1.62004 / 36.3 | element 5 |
| 10 | -30.656 | 1.5 | 1.804 / 46.6 | element 6 |
| 11 | 154.715 | 0.2 | air |  |
| 12 | 24.439 | 5 | 1.51742 / 52.4 | element 7 |
| 13 | -43.006 | d13 | air |  |
| 14 | 37.763 | 4.507 | 1.48749 / 70.2 | element 8 |
| 15 | -16.566 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -38.135 | 4.298 | air |  |
| 17 | -313.64 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 23.702 | 0.157 | air |  |
| 19 | 26.234 | 3.434 | 1.58636 / 60.9 | element 11 |
| 20 | -42.308 | 36.399402 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | 2.062E-05 | -1.995E-08 | 2.183E-11 | -1.578E-12 |
| 20 | 0 | 4.094E-05 | 1.944E-07 | -5.076E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.4 | mm | 0.146 | printed | lens table of Embodiment 5 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 13 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Stop: the patent prints it as 3.10 in front of surface 14.

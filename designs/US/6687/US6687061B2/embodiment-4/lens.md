# Wide-angle lens, 12 elements, 18.5 mm, f/3.5

- lens: US6687061B2/embodiment-4
- source: US6687061B2
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.5
- f_number: 3.5
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 12 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/3.5, with a half field of 50.2 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.39 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d9 | d14 |
|---|---|---|---|
| 1 | infinity | 8.969 | 2.39 |
| 2 | 157.81 | 9.83 | 1.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.578 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 13.764 | 4.892 | air |  |
| 3 | 25.291 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 14.414 | 0.2 | 1.527 / 43.7 | element 3 |
| 5 | 11.542 | 3.867 | air | asphere |
| 6 | 27.533 | 3.289 | 1.65632 / 33.1 | element 4 |
| 7 | -669.297 | 0.2 | air |  |
| 8 | 69.825 | 1.3 | 1.72916 / 54.7 | element 5 |
| 9 | 15.016 | d9 | air |  |
| 10 | 27.328 | 7 | 1.62004 / 36.3 | element 6 |
| 11 | -28.446 | 1.5 | 1.804 / 46.6 | element 7 |
| 12 | 205.397 | 0.2 | air |  |
| 13 | 23.242 | 5 | 1.51742 / 52.4 | element 8 |
| 14 | -33.121 | d14 | air |  |
| 15 | 40.798 | 4.865 | 1.48749 / 70.2 | element 9 |
| 16 | -16.31 | 1.4 | 1.84666 / 23.8 | element 10 |
| 17 | -41.713 | 2.906 | air |  |
| 18 | -408.606 | 1.949 | 1.834 / 37.2 | element 11 |
| 19 | 22.117 | 0.484 | air |  |
| 20 | 34.073 | 2.595 | 1.58636 / 60.9 | element 12 |
| 21 | -27.465 | 36.401666 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 1.075E-05 | -1.138E-07 | -5.587E-10 | -2.823E-12 |
| 21 | 0 | 3.891E-05 | 2.605E-07 | 2.317E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.4 | mm | 0.146 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 9, 14 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Stop: the patent prints it as 1.00 in front of surface 15.

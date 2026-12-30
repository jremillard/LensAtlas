# Camera lens, 7 elements, 35 mm, f/2

- lens: US6384987B1/embodiment-2
- source: US6384987B1
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system". It
has 7 elements and one aspheric surface. The focal length is 35 mm at f/2, with a half field of 32.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.241 | 1.5 | 1.51823 / 59 | element 1 |
| 2 | 18.857 | 15.822 | air |  |
| 3 | 29.73 | 8.5 | 1.7725 / 49.6 | element 2 |
| 4 | -28.916 | 1.5 | 1.59551 / 39.2 | element 3 |
| 5 | 1117.957 | 6.566 | air |  |
| 6 | infinity | 7.391 | air | stop in the patent, stop |
| 7 | -17.377 | 1.5 | 1.72825 / 28.5 | 6 in the patent, element 4 |
| 8 | 103.884 | 5.007 | 1.7725 / 49.6 | 7 in the patent, element 5 |
| 9 | -21.608 | 0.1 | air | 8 in the patent |
| 10 | -111.801 | 0.1 | 1.51742 / 52.4 | 9 in the patent, element 6, asphere |
| 11 | -111.801 | 2.436 | 1.804 / 46.6 | 10 in the patent, element 7 |
| 12 | -44.086 | 37.577724 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.695E-05 | -1.509E-08 | -9.397E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.58 | mm | 0.15 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

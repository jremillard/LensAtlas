# Camera lens, 6 elements, 35 mm, f/2.1

- lens: US6384987B1/embodiment-3
- source: US6384987B1
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.1
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system". It
has 6 elements and one aspheric surface. The focal length is 35 mm at f/2.1, with a half field of
32.2 degrees.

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
| 1 | 160.119 | 1.5 | 1.51823 / 59 | element 1 |
| 2 | 19.349 | 15.903 | air |  |
| 3 | 29.12 | 8.5 | 1.7725 / 49.6 | element 2 |
| 4 | -30.077 | 1.4 | 1.62004 / 36.3 | element 3 |
| 5 | -664.144 | 6.894 | air |  |
| 6 | infinity | 7.445 | air | stop in the patent, stop |
| 7 | -16.979 | 1.3 | 1.72825 / 28.5 | 6 in the patent, element 4 |
| 8 | 117.371 | 5.414 | 1.804 / 46.6 | 7 in the patent, element 5 |
| 9 | -21.927 | 0.1 | air | 8 in the patent |
| 10 | -104.566 | 2.614 | 1.6691 / 55.4 | 9 in the patent, element 6, asphere |
| 11 | -40.709 | 36.886847 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.395E-05 | -1.366E-08 | -6.421E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.93 | mm | 0.148 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

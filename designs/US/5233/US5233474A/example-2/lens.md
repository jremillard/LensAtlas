# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US5233474A/example-2
- source: US5233474A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Wide-angle lens system". It has 5
elements and one aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 37.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.685 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1293.91 | 10.43 | 1.6968 / 55.5 | element 1 |
| 2 | -1752.26 | 0.35 | air |  |
| 3 | 231.48 | 8.34 | 1.58913 / 61.2 | element 2 |
| 4 | 49.86 | 75.68 | air |  |
| 5 | 82.91 | 35.13 | 1.7423 / 49.3 | element 3 |
| 6 | -157.81 | 17.37 | air |  |
| 7 | -85.22 | 6.95 | 1.7618 / 27.1 | element 4, asphere |
| 8 | 121.14 | 3.17 | air |  |
| 9 | 658.35 | 12 | 1.6968 / 55.5 | element 5 |
| 10 | -61.86 | 128.428552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -9.03E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 128.1 | mm | 0.512 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it in the space in front of the fourth lens, without a distance. The middle
  of the space is taken.

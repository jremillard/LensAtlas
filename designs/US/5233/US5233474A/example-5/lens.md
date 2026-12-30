# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US5233474A/example-5
- source: US5233474A
- example: Example 5, in text.md
- type: camera lens
- elements: 6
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

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Wide-angle lens system". It has 6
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
- Stop: 8.775 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1280.32 | 10.43 | 1.58913 / 61.2 | element 1 |
| 2 | -1292.08 | 0.35 | air |  |
| 3 | 251.03 | 8.34 | 1.62041 / 60.3 | element 2 |
| 4 | 50.21 | 69.57 | air |  |
| 5 | 82.29 | 38.23 | 1.7725 / 49.6 | element 3 |
| 6 | -179.98 | 17.55 | air |  |
| 7 | -87.16 | 0.35 | 1.5438 / 39.4 | element 4, asphere |
| 8 | -87.16 | 6.95 | 1.7847 / 26.2 | element 5 |
| 9 | 119.65 | 2.09 | air |  |
| 10 | 549.54 | 11.1 | 1.7725 / 49.6 | element 6 |
| 11 | -65.54 | 127.51962 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 1.073 | -9.526E-07 | 8.552E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 127.5 | mm | 0.51 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it in the space in front of the fourth lens, without a distance. The middle
  of the space is taken.

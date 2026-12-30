# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US5233474A/example-3
- source: US5233474A
- example: Example 3, in text.md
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
- Stop: 8.805 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1208.36 | 10.42 | 1.60311 / 60.7 | element 1 |
| 2 | -1208.36 | 0.35 | air |  |
| 3 | 303.35 | 8.69 | 1.62041 / 60.3 | element 2 |
| 4 | 51.59 | 68.03 | air |  |
| 5 | 78.76 | 38.61 | 1.7725 / 49.6 | element 3 |
| 6 | -212.36 | 17.61 | air |  |
| 7 | -90.34 | 0.35 | 1.5438 / 39.4 | element 4, asphere |
| 8 | -90.34 | 6.95 | 1.78472 / 25.7 | element 5 |
| 9 | 121.43 | 2.19 | air |  |
| 10 | 663.25 | 11.23 | 1.7725 / 49.6 | element 6 |
| 11 | -64.56 | 126.355169 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -1.2972E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 126.8 | mm | 0.507 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it in the space in front of the fourth lens, without a distance. The middle
  of the space is taken.

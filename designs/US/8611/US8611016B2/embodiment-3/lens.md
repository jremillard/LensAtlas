# Zoom lens, 17 elements, 17.51 mm, f/3.61

- lens: US8611016B2/embodiment-3
- source: US8611016B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.51
- f_number: 3.61
- half_field_deg: 35.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 8 aspheric surfaces. The focal length is 17.51
mm at f/3.61, with a half field of 35.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0198 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.8774 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 51.1199 | 8.2057 | 1.497 / 81.6 | element 2 |
| 3 | -309.8405 | 0.15 | air |  |
| 4 | 46.9303 | 4.8727 | 1.618 / 63.4 | element 3 |
| 5 | 153.2666 | 1.8951 | air |  |
| 6 | -78.1668 | 0.3 | 1.5134 / 52.9 | element 4, asphere |
| 7 | -69.056 | 1.05 | 1.883 / 40.8 | element 5 |
| 8 | 14.6086 | 4.087 | air |  |
| 9 | -26.2586 | 0.8 | 1.72916 / 54.7 | element 6 |
| 10 | 54.9667 | 0.15 | air |  |
| 11 | 32.5754 | 2.2909 | 1.94595 / 18 | element 7 |
| 12 | -229.6823 | 38.9164 | air |  |
| 13 | 17.1027 | 3.8662 | 1.68893 / 31.1 | element 8, asphere |
| 14 | -252.1369 | 1.8355 | air | asphere |
| 15 | 78.9486 | 0.8 | 1.85014 / 30.1 | element 9 |
| 16 | 11.5076 | 4.2801 | 1.497 / 81.6 | element 10 |
| 17 | -128.6616 | 1.5 | air |  |
| 18 | infinity | 3.5 | air | stop |
| 19 | 31.4057 | 3.0985 | 1.55332 / 71.7 | element 11, asphere |
| 20 | -22.9945 | 0.6 | 1.80518 / 25.5 | element 12 |
| 21 | -38.0884 | 3.1949 | air |  |
| 22 | 23.5604 | 0.6 | 1.83481 / 42.7 | element 13 |
| 23 | 12.0238 | 2.6467 | air |  |
| 24 | -15.5011 | 0.6 | 1.8042 / 46.5 | element 14 |
| 25 | 309.5236 | 2.1093 | 1.78472 / 25.7 | element 15 |
| 26 | -40.5984 | 0.15 | air |  |
| 27 | 40.4163 | 3.0154 | 1.5311 / 56 | element 16, asphere |
| 28 | -46.2137 | 27.7342 | air | asphere |
| 29 | 21.4448 | 4.8483 | 1.5067 / 70.5 | element 17, asphere |
| 30 | 186.7431 | 15.62371 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.93253E-05 | -3.16908E-08 | -6.40929E-10 | 3.54689E-12 | 2.66112E-24 | -2.02843E-28 |
| 13 | 0 | -9.80366E-06 | 1.05306E-08 | 0 | 0 | 0 | 0 |
| 14 | 0 | 1.02788E-05 | 1.48632E-08 | 0 | 0 | 0 | 0 |
| 19 | 0 | -8.80224E-06 | 3.58312E-08 | -8.16452E-10 | 1.02445E-11 | 0 | 0 |
| 27 | 0 | 4.18434E-05 | 1.14558E-08 | 0 | 0 | 0 | 0 |
| 28 | 0 | 1.29529E-05 | 1.47395E-07 | 0 | 0 | 0 | 0 |
| 29 | 0 | 9.80214E-06 | -1.0095E-08 | 0 | 0 | 0 | 0 |
| 30 | 0 | 3.88774E-05 | -6.79912E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.51 | mm | 0.07 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.97 | mm | 0.0639 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 35.0198 deg | 10.815 | mm | 0.216 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 15.6237). The
  patent means something else, or the number was misread.
- The space after surface 5, 12, 17, 21, 28 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

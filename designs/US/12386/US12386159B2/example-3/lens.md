# Zoom lens, 16 elements, 11.3 mm, f/4.61

- lens: US12386159B2/example-3
- source: US12386159B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.3
- f_number: 4.61
- half_field_deg: 26.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements and 3 aspheric surfaces. The focal
length is 11.3 mm at f/4.61, with a half field of 26.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.4137 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.2613 | 2.4 | 1.7725 / 49.61 | element 1 |
| 2 | 16.1746 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 13.0027 | 10.79 | air | asphere |
| 4 | 99.2765 | 0.2 | 1.55389 / 38.09 | element 3, asphere |
| 5 | 91.8259 | 1.5 | 1.7725 / 49.61 | element 4 |
| 6 | 21.4633 | 4.89 | air |  |
| 7 | 120 | 1.3 | 1.7725 / 49.61 | element 5 |
| 8 | 59.6747 | 7.41 | air |  |
| 9 | 43.1309 | 3.59 | 1.71736 / 29.58 | element 6 |
| 10 | -750 | 30.4632 | air |  |
| 11 | 23.8089 | 1.88 | 1.5168 / 63.88 | element 7 |
| 12 | 101.019 | 2.23 | air |  |
| 13 | -114.581 | 0.8 | 1.91082 / 35.25 | element 8 |
| 14 | -40.4733 | 1.43 | 1.72825 / 28.38 | element 9 |
| 15 | -52.685 | 1.28 | air |  |
| 16 | infinity | 2.76367 | air | stop |
| 17 | 26.5144 | 2.55 | 1.53172 / 48.78 | element 10 |
| 18 | -14.8795 | 0.9 | 1.90366 / 31.27 | element 11 |
| 19 | -32.8111 | 1.5 | air |  |
| 20 | -1986.21 | 0.8 | 1.91082 / 35.25 | element 12 |
| 21 | 21.4616 | 1.80903 | air |  |
| 22 | 19.6202 | 1.79 | 1.5168 / 63.88 | element 13 |
| 23 | 103.813 | 13.6245 | air |  |
| 24 | -59.9998 | 1.56 | 1.5311 / 55.91 | element 14 |
| 25 | -33.5052 | 0.5 | air | asphere |
| 26 | 34.3198 | 0.8 | 1.91082 / 35.25 | element 15 |
| 27 | 15.1432 | 5.39 | 1.48749 / 70.24 | element 16 |
| 28 | -259.404 | 15.10303 | air |  |
| 29 | infinity | 2 | 1.5168 / 63.88 |  |
| 30 | infinity | 0.101662 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.7131 | 1.03E-05 | 2.72E-08 | -1.1E-10 | 8.6E-13 |
| 4 | 11.1204 | 1.25E-06 | -1.11E-08 | 1.38E-10 | -2.23E-13 |
| 25 | 0 | 2.71E-05 | 7.25E-08 | -6.06E-10 | 6.36E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.101662). The
  patent means something else, or the number was misread.
- The space after surface 10, 16, 19, 21, 23, 28 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

# Zoom lens, 16 elements, 10.3 mm, f/4.63

- lens: US12386159B2/example-2
- source: US12386159B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 4.63
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements and 3 aspheric surfaces. The focal
length is 10.3 mm at f/4.63, with a half field of 28.2 degrees.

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
- Half field: 28.1988 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.922 | 2.4 | 1.7725 / 49.61 | element 1 |
| 2 | 17.7951 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 13.0065 | 10.96 | air | asphere |
| 4 | 44.9602 | 0.2 | 1.55389 / 38.09 | element 3, asphere |
| 5 | 46.0476 | 1.5 | 1.7725 / 49.61 | element 4 |
| 6 | 20.8512 | 5.49 | air |  |
| 7 | 120 | 1.3 | 1.7725 / 49.61 | element 5 |
| 8 | 36.1878 | 5.92 | air |  |
| 9 | 37.0286 | 3.92 | 1.71736 / 29.58 | element 6 |
| 10 | -749.889 | 32.5917 | air |  |
| 11 | 51.0535 | 2.05 | 1.72825 / 28.38 | element 7 |
| 12 | -32.8904 | 0.8 | 1.91082 / 35.25 | element 8 |
| 13 | 40.7464 | 1.22 | air |  |
| 14 | 22.0824 | 2.28 | 1.5168 / 63.88 | element 9 |
| 15 | -35.2067 | 1.63 | air |  |
| 16 | infinity | 2.94702 | air | stop |
| 17 | 28.7991 | 2.69 | 1.53172 / 48.78 | element 10 |
| 18 | -15.1315 | 0.9 | 1.90366 / 31.27 | element 11 |
| 19 | -34.7347 | 1.5 | air |  |
| 20 | -79.1048 | 0.8 | 1.91082 / 35.25 | element 12 |
| 21 | 55.1803 | 3.20723 | air |  |
| 22 | 18.6322 | 1.56 | 1.5168 / 63.88 | element 13 |
| 23 | 31.533 | 11.4491 | air |  |
| 24 | -60.0021 | 1.43 | 1.5311 / 55.91 | element 14 |
| 25 | -33.4796 | 0.5 | air | asphere |
| 26 | 49.3873 | 0.8 | 1.91082 / 35.25 | element 15 |
| 27 | 15.8208 | 5.23 | 1.48749 / 70.24 | element 16 |
| 28 | -53.1349 | 19.02252 | air |  |
| 29 | infinity | 2 | 1.5168 / 63.88 |  |
| 30 | infinity | 0.107785 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.8998 | -9.02E-06 | -1.45E-08 | 8.99E-11 | 4.58E-13 |
| 4 | -5.6078 | -6.39E-06 | 4.84E-08 | 1.53E-10 | -2.96E-13 |
| 25 | 0 | 4.61E-05 | 2.921E-07 | -3E-09 | 2.17E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.107785). The
  patent means something else, or the number was misread.
- The space after surface 10, 16, 19, 21, 23, 28 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

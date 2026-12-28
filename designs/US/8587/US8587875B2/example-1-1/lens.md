# Camera lens, 7 elements, 5.15 mm, f/2.74

- lens: US8587875B2/example-1-1
- source: US8587875B2
- example: Example 1-1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.74
- half_field_deg: 38.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 7 elements and 2 aspheric surfaces. The focal length is 5.15 mm at
f/2.74, with a half field of 38.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.1579 | 0.95 | 1.84973 / 40.3 | element 1 |
| 2 | 4.8867 | 2.3 | air | asphere |
| 3 | 8.9145 | 1.55 | 1.92286 / 20.88 | element 2 |
| 4 | 16.5874 | 15.3894 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 5.85 | 1.4 | 1.77377 / 47.18 | element 3, asphere |
| 7 | 45.3904 | 0.1 | air |  |
| 8 | 5.2405 | 1.6 | 1.71999 / 50.24 | element 4 |
| 9 | -113.6153 | 0.4 | 2.0033 / 28.27 | element 5 |
| 10 | 3.5525 | 0.57 | air |  |
| 11 | 19.2838 | 1.15 | 1.65844 / 50.88 | element 6 |
| 12 | -20.0191 | 5.0523 | air |  |
| 13 | 19.0671 | 1.5 | 1.603 / 65.47 | element 7 |
| 14 | -41.0965 | 2.2303 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 16 | infinity | 0.29 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 18 | infinity | 0.599616 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8129 | 2.5493E-04 | 3.9905E-06 | -5.5879E-08 | 7.8731E-10 |
| 6 | -0.9266 | 3.5438E-04 | 3.0451E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.57 deg | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

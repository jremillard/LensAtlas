# Wide-angle lens, 15 elements, 19.752 mm, f/1.85

- lens: US12345863B2/example-1
- source: US12345863B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.752
- f_number: 1.85
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system". It has 15 elements and 5 aspheric surfaces. The focal length
is 19.752 mm at f/1.85, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.9736 | 2.2 | 1.6968 / 55.53 | element 1 |
| 2 | 22.7534 | 8.128 | air |  |
| 3 | 44.6575 | 1.55 | 1.7725 / 49.62 | element 2 |
| 4 | 23.5501 | 0.05 | 1.5138 / 52.97 | element 3 |
| 5 | 19.532 | 10.056 | air | asphere |
| 6 | -2091.0337 | 1.6 | 1.49782 / 82.57 | element 4 |
| 7 | 28.5475 | 5.1 | 1.95375 / 32.33 | element 5 |
| 8 | 62.533 | 3.83333 | air |  |
| 9 | 49.0421 | 4.8 | 1.804 / 46.6 | element 6 |
| 10 | -423.4257 | 9.69148 | air |  |
| 11 | 62.2274 | 5 | 1.95375 / 32.33 | element 7 |
| 12 | -31.1515 | 1.1 | 1.84666 / 23.8 | element 8 |
| 13 | 109.4389 | 7.476 | air |  |
| 14 | infinity | 4.522 | air | stop |
| 15 | -21.9847 | 1.1 | 1.6398 / 34.55 | element 9 |
| 16 | 180.9758 | 0.2 | air |  |
| 17 | 28.8999 | 6.5 | 1.49782 / 82.57 | element 10 |
| 18 | -32.6652 | 0.2 | air |  |
| 19 | 40.2245 | 7.6 | 1.49782 / 82.57 | element 11 |
| 20 | -21.1001 | 1.2 | 1.95375 / 32.33 | element 12 |
| 21 | -133.5276 | 0.2 | air |  |
| 22 | 46.5098 | 4.369 | 1.963 / 24.11 | element 13 |
| 23 | -174.4889 | 7.98377 | air |  |
| 24 | -114.5192 | 1.6 | 1.861 / 37.1 | element 14, asphere |
| 25 | -200 | 8.05896 | air | asphere |
| 26 | -41.2363 | 2 | 1.861 / 37.1 | element 15, asphere |
| 27 | -52.6527 | 13.307079 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1 | 2.25913E-06 | -1.46119E-09 | -3.6526E-11 | 7.29186E-14 | -1.225E-16 |
| 24 | 0 | -2.36949E-05 | 4.59449E-08 | -2.40149E-10 | 4.37008E-14 | 0 |
| 25 | 0 | 1.03885E-05 | -1.05283E-08 | 2.5373E-10 | -2.36282E-12 | 5.6556E-15 |
| 26 | 0 | 5.70338E-05 | -5.96569E-07 | 1.49791E-09 | -2.21943E-12 | 0 |
| 27 | 0 | 6.20655E-05 | -5.08156E-07 | 1.34161E-09 | -1.31454E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.752 | mm | 0.079 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.307 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, aspheric
  terms.
- Aspheric A10 values printed with a letter l for the digit 1 are read as 1; fB = 32.742 is the
  focal length of group B, the back focus is Bf = 13.307.
- **Doubtful value** `ih` (calculated 20.5775): printed Y 21.700; the chief ray at 47 deg lands at
  20.58.

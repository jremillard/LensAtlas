# Wide-angle lens, 19 elements, 16.5 mm, f/2.91

- lens: US12578562B2/table-1
- source: US12578562B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.5
- f_number: 2.91
- half_field_deg: 52.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system". It has 19 elements and 5 aspheric surfaces. The focal length
is 16.5 mm at f/2.91, with a half field of 52.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.752 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.5721 | 2.8 | 1.82098 / 42.5 | element 1, asphere |
| 2 | 17.0784 | 9.901 | air | asphere |
| 3 | 60.0168 | 2 | 1.82098 / 42.5 | element 2 |
| 4 | 39.8844 | 8.959 | air | asphere |
| 5 | -47.0446 | 1.7 | 1.456 / 91.37 | element 3 |
| 6 | 99.5616 | 0.2 | air |  |
| 7 | 69.7654 | 4.418 | 2.00069 / 25.46 | element 4 |
| 8 | -360.6089 | 31.4289 | air |  |
| 9 | 50.9989 | 1.1 | 1.963 / 24.11 | element 5 |
| 10 | 26 | 5.6 | 1.6727 / 32.18 | element 6 |
| 11 | -343.9963 | 7.01271 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 51.3179 | 3.6 | 1.81666 / 29.3 | element 7 |
| 14 | 546.1825 | 0.2 | air |  |
| 15 | 55.6602 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 25.9737 | 8.1 | 1.48749 / 70.32 | element 9 |
| 17 | -49.8592 | 1.0009 | air |  |
| 18 | infinity | 3.685 | air | stop |
| 19 | -47.2832 | 1.1 | 1.95375 / 32.33 | element 10 |
| 20 | -294.7144 | 1.387 | air |  |
| 21 | -67.3393 | 1.1 | 1.95375 / 32.33 | element 11 |
| 22 | 97.3774 | 0.2 | air |  |
| 23 | 40.3224 | 3.3 | 1.92286 / 20.88 | element 12 |
| 24 | -773.0582 | 1.5 | air |  |
| 25 | infinity | 6.55312 | air |  |
| 26 | 73.8132 | 1.1 | 1.95375 / 32.33 | element 13 |
| 27 | 20.7413 | 6 | 1.49782 / 82.57 | element 14 |
| 28 | -161.3154 | 0.2 | air |  |
| 29 | 26.696 | 9.3 | 1.49782 / 82.57 | element 15 |
| 30 | -23.874 | 1.2 | 1.95375 / 32.33 | element 16 |
| 31 | -34.0639 | 2.8483 | air |  |
| 32 | 636.0259 | 3.55 | 1.80809 / 22.74 | element 17 |
| 33 | -42.6926 | 0.2 | air |  |
| 34 | -54.4744 | 1.4 | 1.85108 / 40.12 | element 18 |
| 35 | 98.1829 | 7.40501 | air | asphere |
| 36 | -22.0542 | 1.4 | 1.82098 / 42.5 | element 19 |
| 37 | -32.0038 | 14.91437 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.00559E-06 | 5.63388E-09 | -7.40263E-12 | 3.873E-15 |
| 2 | -1 | 3.6066E-06 | 9.14891E-09 | 1.27298E-11 | 1.51889E-13 |
| 4 | 0 | 4.882E-06 | 4.0755E-09 | -1.87588E-11 | -1.59526E-14 |
| 35 | 0 | 1.16601E-05 | 1.03251E-08 | -1.15486E-10 | 1.0465E-12 |
| 37 | 0 | 6.0257E-06 | 7.33824E-09 | 2.29245E-10 | -9.55354E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.5 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.914 | mm | 0.0597 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.752 deg | 20.787 | mm | 0.416 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih` (calculated 19.5628): the printed height may be that of the image sensor,
  or a rounded field angle.

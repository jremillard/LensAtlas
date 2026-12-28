# Wide-angle lens, 7 elements, 4.53 mm, f/1.8718

- lens: US12560782B2/embodiment-1
- source: US12560782B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 1.8718
- half_field_deg: 50.49
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 4.53 mm at f/1.87, with a half field of
50.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.2287 | 0.6 | 1.777 / 49.6 | element 1 |
| 2 | 4.5548 | 4.9502 | air |  |
| 3 | -3.3431 | 1.6907 | 1.601 / 30.4 | element 2, asphere |
| 4 | -6.6665 | 0.1 | air | asphere |
| 5 | 6.2933 | 2.1939 | 1.618 / 26.3 | element 3, asphere |
| 6 | -36.9517 | 0.1906 | air | asphere |
| 7 | -24.3693 | 1.3176 | 1.623 / 60.3 | element 4 |
| 8 | -12.5741 | 0 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 8.2508 | 2.8899 | 1.618 / 60.6 | element 5 |
| 11 | -3.99 | 0.6 | 1.749 / 28.1 | element 6 |
| 12 | 6.6444 | 0.1 | air |  |
| 13 | 7.7338 | 1.6902 | 1.65 / 55.5 | element 7, asphere |
| 14 | -10.2819 | 2.7218 | air | asphere |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.4 | 1.519 / 64.2 |  |
| 18 | infinity | 3.8036 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.26022 | 2.59351E-03 | -1.10782E-04 | 5.54083E-07 | 0 |
| 4 | -2.71647 | 2.46173E-03 | -2.47393E-05 | -6.16987E-07 | 0 |
| 5 | -0.204937 | -1.65008E-05 | 2.58956E-05 | 7.87004E-08 | 0 |
| 6 | -58.7526 | -1.57045E-04 | 6.35081E-05 | -1.02142E-06 | 0 |
| 13 | 0 | 2.44654E-04 | 2.80354E-05 | -7.33986E-07 | 4.00308E-08 |
| 14 | 0 | 1.10893E-03 | 3.28342E-05 | 2.71772E-07 | 4.64438E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5301 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.1256 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.802 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.8748 | mm | 0.071 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.9779 | mm | 0.32 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.786 | mm | 0.0383 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.2516 | mm | 0.026 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 7.0469 | mm | 0.0564 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 7.8769 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.49 deg | 3.325 | mm | 0.0665 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 3.82417): the printed height may be that of the image sensor,
  or a rounded field angle.

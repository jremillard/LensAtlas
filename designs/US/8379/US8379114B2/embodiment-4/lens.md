# Zoom lens, 13 elements, 4.645 to 70.485 mm, f/3.39 to 6.1

- lens: US8379114B2/embodiment-4
- source: US8379114B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.645 to 70.485
- f_number: 3.39 to 6.1
- half_field_deg: 42.39 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 8 aspheric surfaces. The focal length is 4.645 to 70.485 mm at f/3.39 to 6.1,
with a half field of 42.39 to 3.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6454 | 3.38793 | 42.3892 | 0.3 | 17.7 | 2.1955 | 4.9324 | 4.8258 | 0.473132 |
| 2 | 18.6011 | 5.02654 | 11.8634 | 12.6258 | 5.4577 | 9.927 | 2.9361 | 6.822 | 0.516731 |
| 3 | 70.4851 | 6.10042 | 3.1098 | 23.576 | 0.9788 | 14.6285 | 7.249 | 2.5091 | 0.460984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5335 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 28.6975 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 28.6975 | 2.6202 | 1.497 / 81.6 | element 3 |
| 4 | -167.0071 | 0.15 | air |  |
| 5 | 23.5615 | 1.7234 | 1.72916 / 54.7 | element 4 |
| 6 | 57.3458 | d6 | air |  |
| 7 | 26.004 | 0.3 | 1.85135 / 40.1 | element 5, asphere |
| 8 | 5.0726 | 3.6709 | air | asphere |
| 9 | -8.862 | 0.3 | 1.713 / 53.9 | element 6 |
| 10 | 102.8912 | 0.15 | air |  |
| 11 | 20.3016 | 1.2341 | 1.94595 / 18 | element 7 |
| 12 | -54.4829 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 5.1095 | 3.2609 | 1.52501 / 70.3 | element 8, asphere |
| 15 | -12.4394 | 0.3626 | air | asphere |
| 16 | -50.0079 | 0.9939 | 1.6968 / 55.5 | element 9 |
| 17 | -9.4306 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -9.4306 | 0.4 | 1.684 / 31.3 | element 11 |
| 19 | 14.514 | d19 | air | asphere |
| 20 | 213.3142 | 0.5 | 1.684 / 31.3 | element 12 |
| 21 | 15.0036 | d21 | air | asphere |
| 22 | 11.522 | 2.0525 | 1.52501 / 70.3 | element 13, asphere |
| 23 | -42.7017 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.29016E-04 | 2.9019E-06 | -1.12455E-07 | 1.26618E-09 | 0 |
| 8 | 0 | -2.5873E-04 | -1.88614E-05 | 1.55667E-06 | -7.93547E-08 | 0 |
| 14 | 0 | -3.22933E-04 | -2.40404E-05 | -2.72257E-08 | -1.34244E-07 | 0 |
| 15 | 0 | 2.34703E-06 | -2.88793E-05 | -4.99722E-07 | 0 | 0 |
| 19 | 0 | 1.82516E-03 | 8.73655E-05 | 3.90359E-06 | 4.73697E-08 | 0 |
| 21 | 0 | 2.72307E-05 | 6.2591E-06 | -5.88975E-07 | 2.38168E-08 | 0 |
| 22 | 0 | -6.0198E-04 | 4.782E-05 | -2.82173E-06 | 8.19441E-08 | -1.60425E-09 |
| 23 | 0 | -6.54335E-04 | 3.22551E-05 | -1.06168E-06 | -5.39506E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6454 | mm | 0.0186 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.47349 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3892 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 18.6011 | mm | 0.0744 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51758 | mm | 0.0093 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.8634 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 70.4851 | mm | 0.282 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46322 | mm | 0.0352 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1098 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

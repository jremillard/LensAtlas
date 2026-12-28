# Wide-angle lens, 7 elements, 3.197 mm, f/1.4

- lens: US9989738B2/embodiment-6
- source: US9989738B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.197
- f_number: 1.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 8 aspheric surfaces. The focal length is 3.197 mm at f/1.4,
with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.949 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.54272372 | 3.432 | 1.702 / 41.15 | element 1 |
| 2 | 9.468859275 | 6.548 | air |  |
| 3 | -33.40025355 | 2.029 | 1.564 / 60.67 | element 2 |
| 4 | 9.120256104 | 1.867 | air |  |
| 5 | 25.80118627 | 17.777 | 1.65 / 21.4 | element 3, asphere |
| 6 | -100.9252396 | 2.666 | air | asphere |
| 7 | infinity | -1.189 | air | stop |
| 8 | 9.019390097 | 2.847 | 1.565 / 58 | element 4, asphere |
| 9 | -8.080749176 | 1.507 | air | asphere |
| 10 | -37.37826889 | 0.814 | 1.65 / 21.4 | element 5, asphere |
| 11 | 7.896963025 | 1.081 | air | asphere |
| 12 | 14.6055163 | 3.844 | 1.571 / 52.95 | element 6 |
| 13 | -7.497830214 | 0.05 | air |  |
| 14 | 6.381386989 | 1.082 | 1.65 / 21.4 | element 7, asphere |
| 15 | 4.979362582 | 1.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 3.859 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 9.759016 | 3.764557E-05 | -6.2452E-07 | 2.301827E-08 | -2.976928E-10 |
| 6 | -29.12125 | 5.390568E-04 | -1.751594E-05 | 3.115829E-07 | -3.702664E-09 |
| 8 | -1.072441 | 8.756547E-04 | -1.467372E-05 | 1.72478E-07 | 3.81686E-09 |
| 9 | -8.793291 | 3.586702E-04 | -1.246489E-05 | 4.079605E-07 | -3.849443E-09 |
| 10 | 22.03731 | -1.155994E-03 | 4.799294E-05 | -2.765902E-07 | -2.573971E-08 |
| 11 | -12.76769 | -5.965575E-04 | 6.857593E-05 | 1.777644E-06 | -8.299374E-08 |
| 14 | -0.4073293 | -2.189264E-03 | -1.003559E-04 | 9.841005E-06 | -1.987542E-07 |
| 15 | -1.124367 | -7.902172E-04 | -7.598264E-05 | 1.279598E-05 | -1.604825E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1969 | mm | 0.0128 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.115 | mm | 0.129 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.453 | mm | 0.0996 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.194 | mm | 0.266 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.002 | mm | 0.064 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.877 | mm | 0.079 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.226 | mm | 0.0738 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -49.79 | mm | 0.398 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 33.4616), `f_element5` (calculated -9.95956): element
  focal lengths are computed at the 555 nm reference wavelength, the printed indices are d-line
  values (about 1% difference for high-dispersion material).

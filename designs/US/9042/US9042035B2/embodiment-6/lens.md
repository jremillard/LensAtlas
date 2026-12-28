# Miniature camera lens, 5 elements, 7.498 mm, f/1.87

- lens: US9042035B2/embodiment-6
- source: US9042035B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.498
- f_number: 1.87
- half_field_deg: 33.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.498 mm at
f/1.87, with a half field of 33.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.171 | 1.56 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -21.305 | 0 | air | asphere |
| 3 | infinity | 0.452 | air | stop |
| 4 | -5.92 | 0.6 | 1.65055 / 21.53 | element 2, asphere |
| 5 | -600 | 0.587 | air | asphere |
| 6 | 3.176 | 0.83 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 4.693 | 0.8 | air | asphere |
| 8 | -29.682 | 1.48 | 1.53113 / 55.75 | element 4, asphere |
| 9 | -2.188 | 0.777 | air | asphere |
| 10 | -2.362 | 0.6 | 1.53113 / 55.75 | element 5, asphere |
| 11 | 7.787 | 0.313 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.375E-03 | -6.011E-04 | 1.447E-04 | -4.706E-05 | 0 |
| 2 | 0 | -2.173E-03 | -5.832E-04 | -4.442E-04 | 5.117E-05 | 0 |
| 4 | 0 | 7.991E-03 | -9.641E-04 | -6.472E-04 | 1.141E-04 | 0 |
| 5 | 0 | -2.81E-03 | 2.123E-03 | -6.564E-04 | 6.648E-05 | 0 |
| 6 | 0 | -1.865E-02 | 9.913E-04 | -1.235E-04 | -1.869E-08 | 0 |
| 7 | 0 | -3.072E-03 | -2.242E-03 | 2.795E-04 | -2.85E-05 | 0 |
| 8 | 0 | 4.275E-04 | 3.206E-04 | -1.842E-04 | -1.07E-05 | 0 |
| 9 | -4.789 | -1.432E-02 | 4.78E-03 | -7.789E-04 | 4.104E-05 | 0 |
| 10 | -6.21 | -1.045E-02 | 6.585E-04 | -2.012E-04 | 2.408E-06 | 0 |
| 11 | 0.6878 | -1.158E-02 | 8.186E-04 | -8.38E-05 | 3.277E-06 | -4.327E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.498 | mm | 0.03 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.711 | mm | 0.00684 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.25 deg | 4.84 | mm | 0.0968 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 1.71861): printed BF is the table's image distance
  (0.313+0.3/1.5168+1.2=1.711), not the paraxial focus the patent defines.

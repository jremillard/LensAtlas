# Zoom lens, 16 elements, 1 mm, f/1.84

- lens: US8804243B2/embodiment-3
- source: US8804243B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 11 aspheric surfaces. The focal length is 1 mm at f/1.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.0876 | 0.369 | 2.001 / 29.1 | element 1 |
| 2 | 10.7436 | 0.766 | air |  |
| 3 | 8.3885 | 1.248 | 1.497 / 81.6 | element 2 |
| 4 | -14.9748 | 0.309 | 2.0006 / 25.5 | element 3 |
| 5 | -108.0341 | 0.671 | 1.72916 / 54.7 | element 4 |
| 6 | -9.7869 | 0.05 | air |  |
| 7 | 7.4962 | 0.854 | 1.85135 / 40.1 | element 5 |
| 8 | -34.1626 | 0.235 | air | asphere |
| 9 | -33.5539 | 0.218 | 1.88202 / 37.2 | element 6, asphere |
| 10 | 2.2944 | 0.49011 | air | asphere |
| 11 | -2.6256 | 0.151 | 1.883 / 40.8 | element 7 |
| 12 | 2.6692 | 0.523 | 1.94595 / 18 | element 8 |
| 13 | -14.6013 | 5.657 | air |  |
| 14 | infinity | 0.52 | air | stop |
| 15 | 4.3757 | 0.795 | 1.88202 / 37.2 | element 9, asphere |
| 16 | -7.5001 | 0.10117 | air | asphere |
| 17 | 4.8761 | 0.892 | 1.497 / 81.6 | element 10 |
| 18 | -3.3129 | 0.151 | 2.001 / 29.1 | element 11 |
| 19 | 5.2314 | 1.673 | air |  |
| 20 | 3.0224 | 0.716 | 1.55332 / 71.7 | element 12, asphere |
| 21 | -3.931 | 0.568 | air | asphere |
| 22 | -4.7496 | 0.235 | 1.88202 / 37.2 | element 13, asphere |
| 23 | 2.3488 | 0.40324 | air | asphere |
| 24 | 2.6862 | 1.191 | 1.6935 / 53.2 | element 14, asphere |
| 25 | -2.8881 | 0.151 | 1.92286 / 20.9 | element 15 |
| 26 | -3.8935 | 0.67127 | air |  |
| 27 | -19.1257 | 0.661 | 1.58313 / 59.5 | element 16 |
| 28 | -3.9675 | 0.42629 | air | asphere |
| 29 | infinity | 0.567 | 1.5168 / 64.2 |  |
| 30 | infinity | 0.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 6.24953E-04 | -3.71727E-06 | -3.06231E-07 | 3.39224E-08 |
| 9 | 0 | -1.0149E-03 | 8.77267E-03 | -2.95694E-03 | 0 |
| 10 | 0 | -9.94911E-03 | 1.73167E-02 | 8.98786E-04 | -2.92988E-03 |
| 15 | 0 | -2.78882E-03 | 7.74261E-04 | 0 | 0 |
| 16 | 0 | -1.69391E-03 | 1.04992E-03 | 6.78979E-06 | -1.66932E-05 |
| 20 | 0 | -8.35156E-03 | 3.38207E-03 | -3.57184E-04 | 4.19672E-04 |
| 21 | 0 | 9.4568E-03 | 9.30981E-04 | 1.80279E-04 | 4.66263E-04 |
| 22 | 0 | 1.64707E-02 | -6.87438E-03 | 1.50053E-03 | 5.12418E-03 |
| 23 | 0 | -1.97999E-02 | 1.00321E-02 | -1.66741E-02 | 1.59505E-02 |
| 24 | 0 | -1.86465E-02 | 1.88216E-04 | 4.27601E-04 | -1.56154E-04 |
| 28 | 0 | 7.84114E-02 | -3.22023E-02 | 3.25477E-02 | -1.60098E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 13, 19, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

# Miniature camera lens, 6 elements, 3.96 mm, f/1.94

- lens: US10634875B2/example-5
- source: US10634875B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 1.94
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SHARP KABUSHIKI KAISHA from the patent "Imaging lens". It has 6 elements
and 11 aspheric surfaces. The focal length is 3.96 mm at f/1.94, with a half field of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3605 | air | stop |
| 2 | 1.4822 | 0.6003 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.9654 | 0.0739 | air | asphere |
| 4 | 14.517 | 0.22 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 3.6454 | 0.3253 | air | asphere |
| 6 | 16.7617 | 0.37 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -40.1055 | 0.5066 | air | asphere |
| 8 | -2.6789 | 0.4338 | 1.5443 / 55.86 | element 4, asphere |
| 9 | -1.1335 | 0.0647 | air | asphere |
| 10 | 5.7982 | 0.49 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.2715 | 0.3204 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.7249 | air |  |
| 14 | -5.0688 | 0.34 | 1.5348 / 55.66 | element 6, asphere |
| 15 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.7258868 | 2.010536E-02 | 4.598823E-02 | -8.765802E-02 | 1.029925E-01 | -7.285853E-02 | 3.432288E-02 | -1.980244E-02 |
| 3 | 0 | -1.083129E-01 | 1.956202E-01 | -3.702047E-01 | 6.912813E-01 | -9.606793E-01 | 6.925155E-01 | -1.99764E-01 |
| 4 | 0 | -1.216047E-01 | 3.811572E-01 | -5.713462E-01 | 7.915984E-01 | -9.246998E-01 | 6.783978E-01 | -2.033564E-01 |
| 5 | 13.83915 | -8.231056E-02 | 4.783715E-01 | -1.55073E+00 | 3.975351E+00 | -6.466159E+00 | 5.702728E+00 | -2.05549E+00 |
| 6 | 60.30071 | -1.266753E-01 | -7.291678E-02 | 8.635787E-01 | -3.701416E+00 | 7.216027E+00 | -6.925473E+00 | 2.650943E+00 |
| 7 | 0 | -1.041428E-01 | 5.181238E-02 | -1.367315E-01 | -4.266249E-02 | 3.43847E-01 | -3.941735E-01 | 1.546324E-01 |
| 8 | 0 | -8.73339E-03 | 1.348496E-01 | -4.06E-01 | 5.347362E-01 | -3.994293E-01 | 1.538365E-01 | -2.293918E-02 |
| 9 | -4.983428 | -1.196548E-01 | 1.661856E-01 | -2.202263E-01 | 1.906699E-01 | -8.546144E-02 | 1.866988E-02 | -1.592453E-03 |
| 10 | 0 | -1.282312E-01 | 1.053793E-02 | 1.244727E-02 | -3.484695E-03 | 1.762563E-04 | 3.91217E-05 | -4.003018E-06 |
| 11 | -7.398042 | -7.150668E-02 | 2.321982E-02 | -6.598116E-03 | 1.19256E-03 | -1.310195E-04 | 6.778041E-06 | 0 |
| 14 | 0 | 2.657448E-02 | -2.735655E-03 | -2.150187E-05 | 3.109329E-05 | -2.449452E-06 | 6.146904E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.5 deg | 3.43 | mm | 0.0686 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

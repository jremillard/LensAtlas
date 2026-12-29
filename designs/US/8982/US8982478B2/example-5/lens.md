# Miniature camera lens, 5 elements, 4.17 mm

- lens: US8982478B2/example-5
- source: US8982478B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.4
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.621 | 0.739 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -23.2832 | 0.096 | air | asphere |
| 4 | -25.5476 | 0.333 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.9507 | 0.266 | air | asphere |
| 6 | 8.1176 | 0.351 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -27.7216 | 0.474 | air | asphere |
| 8 | -2.8732 | 0.371 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -4.0498 | 0.146 | air | asphere |
| 10 | 1.144 | 0.466 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.0357 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -22.9231 | -1.27937E-02 | 8.11374E-01 | -8.64126E-01 | 1.42845E+00 | -1.57781E+01 | 6.1707E+01 | -1.17935E+02 |
| 3 | -710.668 | -2.10854E-02 | -2.89761E-03 | 3.44642E-01 | -1.93221E+00 | 4.09952E+00 | -3.47969E+00 | 1.36836E+00 |
| 4 | -39.1857 | 3.58986E-03 | -5.28653E-02 | -1.17623E-01 | 1.86051E+00 | -7.50299E+00 | 1.43714E+01 | -1.05026E+01 |
| 5 | -1.41866 | 3.6E-02 | -2.2246E-01 | 6.01738E-01 | -8.61234E-01 | 5.57675E-01 | 5.33932E-01 | -1.02669E+00 |
| 6 | -119.255 | -1.85901E-01 | 9.45445E-01 | -2.6356E+00 | 3.7588E+00 | -3.25309E+00 | 1.54078E+00 | -1.49244E+00 |
| 7 | -1800.91 | 2.20958E-02 | -1.35764E-01 | 8.34778E-01 | -1.991E+00 | 1.0868E+00 | 6.81354E-01 | 6.06699E-01 |
| 8 | -77.1306 | -1.63858E-01 | 7.2517E-01 | -1.07486E+00 | 1.18623E+00 | -6.9318E-01 | -8.9904E-01 | 8.96312E-01 |
| 9 | -21.0585 | -3.24824E-02 | -4.5845E-01 | 1.66788E+00 | 2.19835E-01 | -7.70028E+00 | 1.44667E+01 | -1.40305E+01 |
| 10 | -34.6278 | 5.89942E-01 | -7.86081E-01 | -1.53976E-01 | 8.77815E-01 | -5.54387E-01 | -1.93579E-01 | 3.50533E-01 |
| 11 | -4.49648 | 2.45713E-01 | -1.39298E+00 | 3.47527E+00 | -5.43182E+00 | 5.00596E+00 | -2.42301E+00 | 3.0731E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 1.19205E+02 | -5.35027E+01 | 2.58918E+00 | -1.26508E+01 | 3.0815E+01 | -1.98819E+01 | 4.22785E+00 |
| 3 | -5.36454E+00 | 1.1085E+01 | -6.5124E+00 | -2.15179E+00 | 2.81761E+00 | 2.77105E-01 | -5.97777E-01 |
| 4 | -3.02923E+00 | -6.20517E-01 | 2.31515E+01 | -2.77661E+01 | 9.71761E+00 | 1.91318E+00 | -1.4332E+00 |
| 5 | 7.48665E-01 | -1.85802E+00 | 3.04653E+00 | -1.63537E+00 | -3.04747E-01 | 6.86326E-01 | -2.42177E-01 |
| 6 | 4.96813E+00 | -5.93159E+00 | -8.73946E-02 | 4.80958E+00 | -3.48674E+00 | 1.15322E+00 | -1.85806E-01 |
| 7 | -2.48516E+00 | -9.99739E-01 | 7.49212E-01 | -4.24306E-01 | 7.39362E-02 | -1.93415E-01 | 1.11845E-01 |
| 8 | 1.01177E+00 | -1.16567E+00 | -3.3592E-01 | 6.9303E-01 | -1.66722E-01 | -4.63013E-02 | 1.83624E-02 |
| 9 | 9.87611E+00 | -8.9855E+00 | 1.06707E+01 | -9.53721E+00 | 5.18911E+00 | -1.53801E+00 | 1.9073E-01 |
| 10 | -1.14058E-01 | 1.96865E-02 | -2.05452E-02 | 6.18017E-03 | 2.35006E-03 | -1.17051E-03 | 1.0846E-04 |
| 11 | 1.43176E-01 | 8.79538E-02 | -1.39558E-01 | 5.22151E-02 | -4.83535E-03 | -1.24946E-03 | 2.34435E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.44 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

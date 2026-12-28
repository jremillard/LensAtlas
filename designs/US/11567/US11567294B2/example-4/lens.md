# Camera lens, 8 elements, 20 mm, f/1.22

- lens: US11567294B2/example-4
- source: US11567294B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 1.22
- half_field_deg: 20.5
- wavelength_um: 0.75
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 20 mm at f/1.22, with a half field of 20.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.75 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.745 | 2.7527 | 1.68568 / 52.59 | element 1, asphere |
| 2 | 37.2858 | 0.2361 | air | asphere |
| 3 | 11.8755 | 4.2553 | 1.87041 / 40.18 | element 2 |
| 4 | -1304.2244 | 0.7949 | 1.71398 / 27.9 | element 3 |
| 5 | 7.4551 | 2.135 | air |  |
| 6 | infinity | 0.7113 | air | stop |
| 7 | 56.3301 | 3.9394 | 1.68919 / 54.93 | element 4 |
| 8 | -7.3126 | 0.7871 | 1.78771 / 24.87 | element 5 |
| 9 | -35.6681 | 0.236 | air |  |
| 10 | 57.3547 | 4.2424 | 1.82114 / 36.63 | element 6 |
| 11 | -9.4357 | 0.933 | 1.51154 / 51.83 | element 7 |
| 12 | infinity | 1.6989 | air |  |
| 13 | -14.8964 | 0.9443 | 1.67698 / 30.46 | element 8, asphere |
| 14 | infinity | 0.8238 | air | asphere |
| 15 | infinity | 4.3538 | 1.48317 / 69.78 |  |
| 16 | infinity | 0.002954 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.1657536087E-20 | 2.15586997996E-04 | -8.47979693725E-05 | -2.04408098456E-06 | 5.14039956005E-06 | -2.37597509427E-07 | -1.6341162782E-07 |
| 2 | 0 | -5.25843204612E-20 | 2.60664085988E-04 | -7.76129986092E-05 | -9.50198118096E-06 | 6.00688388363E-06 | 2.1338458685E-07 | -2.54328653666E-07 |
| 13 | 0 | -1.918980884E-19 | -4.28401300418E-04 | -6.07797516737E-04 | 3.17255223514E-05 | 1.26726824667E-04 | -1.79474594204E-05 | -1.28569974579E-05 |
| 14 | 0 | 0 | -3.45981846947E-05 | -5.62968503244E-04 | -1.40833825965E-04 | 1.02882862955E-04 | 1.94263312242E-05 | -1.09032765546E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 1.07610154339E-08 | 3.05900060748E-09 | -2.02608664141E-10 | -3.37186008403E-11 | 1.83249612927E-12 | 2.0220012836E-13 | -6.51144847416E-15 |
| 2 | -8.63238297066E-10 | 6.26446872475E-09 | -5.26973164334E-11 | -8.97765705768E-11 | 9.17702068435E-13 | 6.96232344792E-13 | -4.67449654602E-15 |
| 13 | 2.368890379E-06 | 7.75560624753E-07 | -1.5584664338E-07 | -2.87213244836E-08 | 5.55101822374E-09 | 6.37865256125E-10 | -1.0247276214E-10 |
| 14 | -1.43011331441E-06 | 6.67180144445E-07 | 6.44224871571E-08 | -2.45798011394E-08 | -1.76530659627E-09 | 5.36814100835E-10 | 2.68108179239E-11 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 1 | -5.15139236616E-16 | 0 | 0 |
| 2 | -2.26560859932E-15 | 0 | 0 |
| 13 | -7.68998329318E-12 | 7.76636775073E-13 | 3.75198430444E-14 |
| 14 | -6.38723762061E-12 | -1.70981652419E-13 | 3.17996774082E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.76 | mm | 0.015 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `bf` (calculated 4.32532): printed Bf is correct from the last (plano,
  aspheric) surface of the last lens; the calculation started one surface earlier and counted that
  lens as a plate.

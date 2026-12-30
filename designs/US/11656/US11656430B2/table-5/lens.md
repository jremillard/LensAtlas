# Miniature camera lens, 4 elements, 1.41 mm

- lens: US11656430B2/table-5
- source: US11656430B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.41 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.8 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.24.
- Field: not given.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3578 | 1.027 | 1.546 / 56.11 | element 1, asphere |
| 2 | -2.3877 | 0.0346 | air | asphere |
| 3 | -3.8565 | 0.2385 | 1.678 / 19.25 | element 2, asphere |
| 4 | 7.8637 | 0.0883 | air | asphere |
| 5 | infinity | 1.0655 | air | stop |
| 6 | 2.9661 | 0.5571 | 1.678 / 19.25 | element 3, asphere |
| 7 | 6.6492 | 1.4974 | air | asphere |
| 8 | 2.3641 | 0.2814 | 1.536 / 55.74 | element 4, asphere |
| 9 | 0.8296 | 0.6152 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 11 | infinity | 1.528411 | air |  |
| 12 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0353 | -3.2582E-02 | 1.0816E-01 | -7.5077E-01 | 2.6654E+00 | -5.5304E+00 | 6.8243E+00 | -4.9343E+00 | 1.9259E+00 | -3.1373E-01 |
| 2 | -4.7534 | -9.6189E-01 | 4.7622E+00 | -1.0891E+01 | 1.0956E+01 | 2.8832E+00 | -1.9552E+01 | 2.0819E+01 | -9.8613E+00 | 1.8199E+00 |
| 3 | 9.8747 | -1.0059E+00 | 4.5909E+00 | -6.374E+00 | -1.1957E+01 | 6.2289E+01 | -1.0787E+02 | 9.6582E+01 | -4.4643E+01 | 8.4199E+00 |
| 4 | 77.617 | -1.9965E-01 | 7.5607E-01 | 2.2045E-01 | -2.5408E+00 | -1.416E+01 | 8.2426E+01 | -1.6181E+02 | 1.4541E+02 | -5.0698E+01 |
| 6 | -99 | 4.4227E-01 | -1.7329E+00 | 6.3675E+00 | -1.7878E+01 | 3.5112E+01 | -4.6191E+01 | 3.8222E+01 | -1.7842E+01 | 3.5628E+00 |
| 7 | -74.1062 | 2.3026E-02 | 1.9453E-01 | -1.1948E+00 | 3.9991E+00 | -8.8383E+00 | 1.2226E+01 | -1.0353E+01 | 4.9019E+00 | -9.8318E-01 |
| 8 | -22.2669 | -1.0576E+00 | 1.5523E+00 | -4.7092E+00 | 1.6768E+01 | -4.2464E+01 | 6.6024E+01 | -6.0253E+01 | 2.9374E+01 | -5.8519E+00 |
| 9 | -5.1593 | -6.206E-01 | 7.8222E-01 | -6.0212E-01 | -3.5612E-02 | 6.2123E-01 | -6.8477E-01 | 3.8057E-01 | -1.137E-01 | 1.4718E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.41 | mm | 0.00644 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.785 for the last distance. There the rays do not meet: they come together
  1.5284 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- With an object distance of 4, as in example 1, the rays would meet 0.74 behind the last surface,
  close to the printed 0.785. But the patent also prints 1.68 for the total length 6.40 divided by
  the object distance, which is 3.8, so 3.8 stays.
- The printed F-number 3.6 is that of the light at the image, for the near object. The focal length
  divided by the entrance pupil diameter is 0.53 in the patent, and N sin(theta) at the object is
  0.24.

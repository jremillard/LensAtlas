# Camera lens, 7 elements, 10.7 mm, f/2.48

- lens: US9423595B2/example-5
- source: US9423595B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.7
- f_number: 2.48
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 7 elements and 12 aspheric surfaces. The focal length is 10.7 mm at
f/2.48, with a half field of 38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.09762 | 1.121 | 1.6893 / 53.08 | element 1, asphere |
| 2 | 19.11871 | 0.984 | 1.99754 / 20.51 | element 2 |
| 3 | 11.26988 | 0.265 | air | asphere |
| 4 | infinity | 0.311 | air | stop |
| 5 | 27.658 | 0.8 | 1.54492 / 55.89 | element 3, asphere |
| 6 | -3149.77221 | 1.327 | air | asphere |
| 7 | -27.44493 | 0.847 | 1.6417 / 22.45 | element 4, asphere |
| 8 | 26.82311 | 0.208 | air | asphere |
| 9 | -15.23044 | 2.516 | 1.54492 / 55.89 | element 5, asphere |
| 10 | -4.01794 | 0.241 | air | asphere |
| 11 | 41.24786 | 1.287 | 1.6417 / 22.45 | element 6, asphere |
| 12 | 23.09512 | 0.533 | air | asphere |
| 13 | 8.98538 | 1.536 | 1.53409 / 55.87 | element 7, asphere |
| 14 | 3.18211 | 1.231 | air | asphere |
| 15 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.3457568 | 4.4933556E-16 | -6.5312425E-03 | 5.0045097E-02 | -8.6397845E-02 | 8.0859979E-02 | -4.0048382E-02 | 5.0126821E-03 |
| 3 | 1.7469923 | 0 | 2.5813055E-03 | -2.0346612E-02 | 5.7390974E-02 | -8.4061223E-02 | 6.7758319E-02 | -2.5067305E-02 |
| 5 | -8.2196524 | 8.1986497E-16 | 1.5192088E-02 | -7.8032967E-02 | 1.5682238E-01 | -1.7735014E-01 | 1.1142595E-01 | -2.6074164E-02 |
| 6 | 48.890656 | -2.5060083E-16 | -2.4885948E-02 | 8.5624741E-02 | -1.6749463E-01 | 1.8620494E-01 | -1.1679196E-01 | 2.9874926E-02 |
| 7 | 45.834652 | 1.2219291E-15 | -6.3678307E-02 | 2.1181445E-01 | -4.0319664E-01 | 4.3546915E-01 | -2.6973533E-01 | 7.6381255E-02 |
| 8 | 35.454012 | -7.5109805E-16 | -5.8259294E-02 | 1.4163126E-01 | -2.0902905E-01 | 1.7980481E-01 | -8.6688433E-02 | 1.6431971E-02 |
| 9 | -9.061774 | 2.2556042E-17 | -1.3395714E-02 | 8.6622273E-03 | -3.6034638E-03 | 2.6136576E-03 | -1.470268E-03 | 2.6115496E-04 |
| 10 | -0.954093429 | -4.9892151E-16 | -1.0255981E-02 | 1.2403879E-02 | -1.0175567E-02 | 5.7477602E-03 | -2.1391747E-03 | 4.582803E-04 |
| 11 | -26.003901 | -1.9098152E-15 | -1.4738552E-02 | 3.2316725E-02 | -3.2367392E-02 | 1.8055099E-02 | -5.7929459E-03 | 7.9907041E-04 |
| 12 | -11.647593 | -1.4534309E-15 | -1.3837986E-02 | 2.453389E-02 | -1.995708E-02 | 8.8278965E-03 | -2.1931366E-03 | 2.2954172E-04 |
| 13 | -2.2699996 | -5.1481738E-16 | -3.2062464E-02 | 1.4430763E-02 | -4.3108543E-03 | 1.3256554E-03 | -2.9673804E-04 | 2.6678628E-05 |
| 14 | -5.5614528 | -1.1929544E-16 | -1.2490499E-02 | 3.7011728E-03 | 3.0520826E-04 | -3.8611923E-04 | 8.2019864E-05 | -4.5907289E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.4706521E-03 | -3.154595E-03 | 5.4733062E-04 | 7.9230865E-05 | -4.9538959E-05 | 7.9485792E-06 | -4.5409368E-07 |
| 3 | -3.4135219E-03 | 7.308672E-03 | -2.5080777E-03 | -2.401421E-05 | 2.2913263E-04 | -5.7436472E-05 | 4.6936091E-06 |
| 5 | -1.3211167E-02 | 1.1743302E-02 | -2.791046E-03 | -3.6519105E-04 | 3.3736742E-04 | -6.8684462E-05 | 4.8893713E-06 |
| 6 | 9.9713643E-03 | -9.986788E-03 | 2.4920997E-03 | 1.8493815E-04 | -2.2243418E-04 | 4.2918859E-05 | -2.7203208E-06 |
| 7 | 1.1593464E-02 | -1.6678679E-02 | 4.7196605E-03 | -1.3258324E-05 | -2.8470831E-04 | 6.2914857E-05 | -4.5972792E-06 |
| 8 | 4.9136276E-03 | -3.5909851E-03 | 6.9746535E-04 | 3.6511931E-05 | -3.8343484E-05 | 6.273418E-06 | -3.5681163E-07 |
| 9 | 9.7738532E-05 | -5.108857E-05 | 6.5762999E-06 | 6.2857671E-07 | -3.4592278E-07 | 6.1824806E-08 | -4.7340163E-09 |
| 10 | -2.253963E-05 | -1.4208576E-05 | 3.5887724E-06 | -3.1337567E-07 | -8.5594662E-10 | 2.0850537E-09 | -1.306987E-10 |
| 11 | 1.1736742E-04 | -6.8107214E-05 | 9.7515953E-06 | 1.4459006E-07 | -2.0257799E-07 | 2.2632678E-08 | -8.401245E-10 |
| 12 | 2.6568382E-05 | -1.1479922E-05 | 1.2290269E-06 | 2.0499052E-08 | -1.6072931E-08 | 1.3572089E-09 | -3.8199006E-11 |
| 13 | 3.6918683E-06 | -1.2224215E-06 | 1.0573957E-07 | 2.8296002E-09 | -1.2402259E-09 | 9.2754343E-11 | -2.4569825E-12 |
| 14 | -7.3435751E-07 | 1.232911E-07 | -6.9644639E-09 | 1.8739275E-10 | 3.9581873E-11 | -7.9015367E-12 | 3.7513479E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.121 | mm | 0.00848 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

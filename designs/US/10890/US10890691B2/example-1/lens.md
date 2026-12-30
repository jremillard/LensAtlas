# Projection lens with an image inside, 16 elements, 1 mm, f/2.4

- lens: US10890691B2/example-1
- source: US10890691B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 68.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 16 elements with 4 aspheric surfaces. The
focal length is 1 mm at f/2.4, with a half field of 68.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 79.8195 from surface 1.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.8669 | 0.4697 | 1.6779 / 54.89 | asphere |
| 2 | 5.0221 | 1.6247 | air | asphere |
| 3 | 10.8456 | 0.4695 | 1.89286 / 20.36 |  |
| 4 | 3.4009 | 2.1133 | air |  |
| 5 | -5.2458 | 0.4692 | 1.72916 / 54.68 |  |
| 6 | 54.7851 | 0.4713 | air |  |
| 7 | -13.4414 | 3.0143 | 1.85025 / 30.05 |  |
| 8 | -7.0612 | 0.0934 | air |  |
| 9 | 9.4758 | 1.0823 | 1.804 / 46.58 |  |
| 10 | -29.2741 | 7.0431 | air |  |
| 11 | 23.7878 | 0.3756 | 1.84666 / 23.78 |  |
| 12 | 4.5246 | 2.8043 | 1.59282 / 68.62 |  |
| 13 | -5.8404 | 3.6293 | air |  |
| 14 | -13.6687 | 1.409 | 1.58313 / 59.38 | asphere |
| 15 | -4.7778 | 0.0935 | air | asphere |
| 16 | 8.5114 | 2.0742 | 1.497 / 81.61 |  |
| 17 | -45.0381 | 8.5031 | air |  |
| 18 | -5.6412 | 0.9394 | 1.8 / 29.84 |  |
| 19 | 21.4451 | 0.2625 | air |  |
| 20 | 28.6338 | 3.6946 | 1.54072 / 47.23 |  |
| 21 | -5.7519 | 0.0465 | air |  |
| 22 | 12.1571 | 1.9257 | 1.8 / 29.84 |  |
| 23 | -55.8535 | 8.5163 | air |  |
| 24 | infinity | 0.9392 | air | stop |
| 25 | -4.3058 | 1.5784 | 1.84666 / 23.78 |  |
| 26 | 14.6868 | 0.1857 | air |  |
| 27 | -898.3003 | 2.5462 | 1.59282 / 68.62 |  |
| 28 | -7.508 | 0.0473 | air |  |
| 29 | 30.1814 | 2.1192 | 1.53775 / 74.70 |  |
| 30 | -7.3233 | 0.0472 | air |  |
| 31 | 10.0081 | 1.5265 | 1.6968 / 55.53 |  |
| 32 | infinity | 1.7842 | air |  |
| 33 | infinity | 8.6862 | 1.63854 / 55.38 | plane plate |
| 34 | infinity | 2.6301 | air |  |
| 35 | infinity | 0.5165 | 1.51633 / 64.14 | plane plate |
| 36 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.649365129538E-03 | 0 | -4.491470147814E-05 | 0 | 6.885310633761E-08 | 0 | 1.443223577451E-08 | 0 | -2.60755999957E-11 | 0 | -7.350641231103E-12 | 0 | 1.72165585806E-13 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1.664024848793E-03 | 0 | -4.274549643876E-05 | 0 | 2.323222315516E-05 | 0 | -3.103045507732E-07 | 0 | -6.672884634866E-08 | 0 | -1.806402706529E-09 | 0 | 2.563687740837E-10 | 0 | 0 | 0 | 0 |
| 14 | -0.548704336 | 1.853827571488E-03 | 1.419023202978E-02 | -5.973482676195E-03 | -1.082291863847E-03 | 1.142169527966E-03 | -6.315283417514E-04 | 2.279945116005E-04 | 1.159794811555E-04 | -1.110221629935E-04 | 1.970336882685E-06 | 1.662530441335E-05 | -2.22318552141E-06 | -1.239657189713E-06 | 2.332841734569E-07 | 4.702503482364E-08 | -1.027320729267E-08 | -7.270947706602E-10 | 1.714729447122E-10 |
| 15 | -0.264012883 | 1.241566222399E-03 | 1.487003856475E-02 | 2.691814600881E-03 | -5.356500596335E-03 | -1.776210920103E-04 | 1.574070851043E-03 | -3.638062013848E-04 | -2.057973139855E-04 | 9.366928262557E-05 | 9.090028527954E-06 | -9.984943221188E-06 | 4.273203147137E-07 | 5.396853640766E-07 | -6.011836164277E-08 | -1.448999557441E-08 | 2.247329346777E-09 | 1.520370138645E-10 | -2.880011567855E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

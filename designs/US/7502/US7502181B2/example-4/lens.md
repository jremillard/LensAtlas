# Miniature camera lens, 5 elements, 6.02 mm, f/2.8

- lens: US7502181B2/example-4
- source: US7502181B2
- example: example 4 of the patent
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 2.8
- half_field_deg: 31.9
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: AI

## Description

A phone lens by Fujinon with even and odd aspheric terms from r^3 to r^10, from the patent "Imaging
lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 2.1534.
- Fields, field angle in deg, in y: 0, 22.3, 31.9.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | odd asphere | 3.4295 | 1.14508 | 1.472819 / 76.6 |  |
| 2 | odd asphere | -11.9463 | 0 | air |  |
| 3 | sphere | infinity | 0.20369 | air | stop |
| 4 | odd asphere | 9.1598 | 0.65001 | 1.609211 / 27.2 |  |
| 5 | odd asphere | 3.9645 | 1.17969 | air |  |
| 6 | odd asphere | -4.5982 | 1.29005 | 1.533308 / 55.5 |  |
| 7 | odd asphere | -2.0212 | 0.1 | air |  |
| 8 | odd asphere | 4.6211 | 0.65121 | 1.609211 / 27.2 |  |
| 9 | odd asphere | 2.3984 | 0.49999 | air |  |
| 10 | odd asphere | 2.1229 | 0.75768 | 1.511558 / 56 |  |
| 11 | odd asphere | 1.6391 | 0.76065 | air |  |
| 12 | sphere | infinity | 0.31043 | 1.518249 / 64.1 |  |
| 13 | sphere | infinity | 0.6448 | air | to the image |
| 14 | sphere | infinity |  |  | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.9127992 | -1.8E-02 | 1.9E-02 | -1.4E-02 | -4E-03 | -7.6E-04 | 8.2E-03 | -4.2E-03 |
| 2 | -27.483638 | 1.5E-02 | -1.3E-02 | -1.3E-03 | -3.8E-03 | 4.5E-04 | 1.7E-03 | -1.2E-03 |
| 4 | 28.0378522 | 1.2E-02 | -2.1E-02 | 1.6E-02 | -2.3E-02 | -1.3E-02 | 2.7E-02 | -9.4E-03 |
| 5 | 2.1494882 | -7.9E-03 | 1.7E-02 | -1.6E-02 | -9.7E-03 | 4.6E-03 | 5.6E-03 | -2.9E-03 |
| 6 | 2.5376019 | -1.7E-02 | 1.5E-02 | 1.2E-03 | -5.3E-03 | -2.5E-04 | 3.1E-03 | -1E-03 |
| 7 | -0.6787105 | -6.8E-03 | 1.1E-02 | -2.6E-04 | -1.5E-03 | -4.9E-04 | 3.5E-04 | 9.6E-05 |
| 8 | -1.578685 | -1.5E-02 | 5.3E-03 | -2.3E-03 | 5.3E-04 | -2.3E-04 | 1.1E-04 | -1.7E-05 |
| 9 | -0.7150138 | -4.9E-02 | 2E-02 | -3E-03 | -8E-04 | 2.8E-04 | 1.7E-05 | -1.1E-05 |
| 10 | -7.2276111 | -3E-02 | 5.4E-03 | 9.1E-04 | 1.2E-04 | -3.3E-05 | -3.4E-05 | 6.9E-06 |
| 11 | -4.723685 | -3E-02 | 7.7E-03 | -1.6E-04 | -2.4E-04 | -5.2E-05 | 1.9E-05 | 2.2E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.0241 | printed | figure 9 |
| f_element1 | focal length of lens 1 |  | 5.77 | mm | 0.0462 | printed | figure 9 |
| f_element2 | focal length of lens 2 |  | -12.04 | mm | 0.0963 | printed | figure 9 |
| f_element3 | focal length of lens 3 |  | 5.75 | mm | 0.046 | printed | figure 9 |
| f_element4 | focal length of lens 4 |  | -9.21 | mm | 0.0737 | printed | figure 9 |
| f_element5 | focal length of lens 5 |  | -29.91 | mm | 0.239 | printed | figure 9 |
| dist | distortion | 0.5875618 um, 15.95 deg | 0.45 | % | 0.1 | plot | figure 13C, read from the plot |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The aspheric terms are printed with two digits only.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The plate in front of the image is a filter and does not count as an element.
- The patent writes its conic term as KA, with KA = 1 for a sphere. K here is KA - 1.
- A second AI corrected the number of elements. The lens data are in figure 8, a picture that it did not have, so it
  could not compare them. The focal lengths of all five lenses and a sharp image support them.

# Wide-angle lens, 7 elements, 2.391 mm, f/2.3

- lens: US10209497B2/example-3
- source: US10209497B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.391
- f_number: 2.3
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 6 aspheric surfaces. The focal length is 2.391 mm at f/2.3, with a half field of
56.4 degrees.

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
- Half field: 56.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.69505 | 1.014 | 1.78957 / 49.04 | element 1 |
| 2 | 3.48138 | 1.288 | air |  |
| 3 | 56.3431 | 0.732 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.68222 | 3.268 | air | asphere |
| 5 | 27.79211 | 2.253 | 1.90043 / 37.37 | element 3 |
| 6 | -8.68247 | 2.006 | air |  |
| 7 | infinity | 0.402 | air | stop |
| 8 | 8.20705 | 1.577 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -2.66149 | 0.225 | air | asphere |
| 10 | -3.44691 | 0.563 | 1.72532 / 28.73 | element 5 |
| 11 | 13.26282 | 0.225 | air |  |
| 12 | 5.19569 | 2.254 | 1.497 / 81.54 | element 6 |
| 13 | -3.80329 | 0.225 | air |  |
| 14 | -10.36119 | 1.014 | 1.6336 / 23.61 | element 7, asphere |
| 15 | -26.19966 | 3.052 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.8080107E-18 | 3.8760761E-02 | -1.2640828E-02 | 1.1237764E-03 | 1.0649668E-04 | -6.6165987E-05 | 6.9566927E-05 |
| 4 | -2.3085677 | 2.8221285E-03 | 3.7858538E-02 | 3.6770295E-03 | -9.0015864E-03 | 1.5938193E-03 | 2.0631361E-03 | -1.0525901E-03 |
| 8 | 0 | 1.4190815E-17 | -2.1748193E-03 | 2.9461798E-03 | -1.3266643E-02 | 1.6594493E-02 | -3.8961864E-03 | -9.6855201E-03 |
| 9 | 0 | -2.255047E-17 | -1.1520721E-04 | 3.1396E-02 | -5.4726015E-02 | 2.6602125E-02 | 1.7327203E-02 | -2.2732318E-02 |
| 14 | 0 | -5.6942601E-18 | -1.0764433E-02 | 1.5562189E-03 | 6.7916792E-03 | -7.2762492E-03 | -2.5603841E-04 | 1.9709164E-03 |
| 15 | 0 | 0 | -6.4014275E-03 | 9.102303E-03 | -1.6702846E-03 | -2.849979E-03 | 6.3271368E-04 | 3.2466602E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -2.5707626E-05 | 1.5063679E-06 | 3.5612923E-07 |
| 4 | -4.551158E-05 | 9.7746767E-05 | -1.3417545E-05 |
| 8 | 4.2654794E-03 | 2.7139836E-03 | -1.5792452E-03 |
| 9 | 4.6734449E-03 | 2.4451008E-03 | -9.0744968E-04 |
| 14 | -4.3760993E-04 | -1.5762188E-04 | 5.3601661E-05 |
| 15 | -8.6572725E-05 | -1.3418549E-05 | 4.333348E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.391 | mm | 0.00956 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

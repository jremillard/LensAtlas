# Zoom lens, 9 elements, 0.995 to 2.997 mm, f/2.06 to 3.66

- lens: US10967794B2/example-2
- source: US10967794B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.995 to 2.997
- f_number: 2.06 to 3.66
- half_field_deg: 101 to 35.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device having zoom lens system, and vehicle having imaging device". It has 9
elements and 8 aspheric surfaces. The focal length is 0.995 to 2.997 mm at f/2.06 to 3.66, with a
half field of 101 to 35.84 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 0.9947 | 2.06113 | 101 | 6.2212 | 0.6 |
| 2 | 2.9974 | 3.66045 | 35.836 | 0.3 | 6.5212 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7404 | 1 | 1.91082 / 35.2 | element 1 |
| 2 | 6.1937 | 4.9766 | air |  |
| 3 | -117.5206 | 1.0403 | 1.80998 / 40.9 | element 2, asphere |
| 4 | 2.0009 | 1.3517 | air | asphere |
| 5 | 6.7582 | 1.1572 | 2.1042 / 17 | element 3 |
| 6 | 32.8064 | d6 | air |  |
| 7 | 3.4056 | 1.04 | 1.83918 / 23.9 | element 4, asphere |
| 8 | 6.9094 | 0.5 | air | asphere |
| 9 | infinity | 0.2223 | air | stop |
| 10 | 4.0337 | 1.4324 | 1.58913 / 61.3 | element 5 |
| 11 | -2.5 | 0.005 | 1.56732 / 42.8 | element 6 |
| 12 | -2.5 | 0.9558 | 1.94595 / 18 | element 7 |
| 13 | 14.3265 | 1.1649 | air |  |
| 14 | 3.3375 | 1.282 | 1.68893 / 31.1 | element 8, asphere |
| 15 | 10.2032 | d15 | air | asphere |
| 16 | 6.8605 | 1.388 | 1.772 / 50 | element 9, asphere |
| 17 | -8.6246 | 0.702 | air | asphere |
| 18 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 500 | -3.79945E-03 | 2.91587E-04 | -1.08682E-05 | 1.637E-07 |
| 4 | -0.74538 | -1.34302E-02 | 3.56576E-04 | 1.22068E-05 | -2.64577E-06 |
| 7 | -1.28353 | 6.42054E-03 | 9.77481E-04 | -7.63095E-05 | 5.64541E-05 |
| 8 | 0 | 4.43274E-03 | 1.03201E-03 | 5.21289E-05 | 9.29893E-05 |
| 14 | 0.214915 | 1.44982E-03 | -6.08124E-04 | 1.8192E-05 | 9.93346E-07 |
| 15 | 0 | 1.39849E-02 | -1.33576E-04 | -7.23755E-06 | -5.93264E-11 |
| 16 | 0 | -4.42218E-04 | 2.53741E-04 | -5.72403E-05 | 4.81152E-07 |
| 17 | 3.64412 | 9.39007E-03 | -6.03189E-04 | -6.02825E-06 | 1.64038E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.9947 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 2.9974 | mm | 0.012 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 35.836 deg, position 2 | 2.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.9208 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

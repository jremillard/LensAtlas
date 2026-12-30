# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10488634B2/table-7
- source: US10488634B2
- example: TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 80.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 6 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 80.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.9 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image: surface 9, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.186 | 0.38 | 1.53110 / 56.00 | element 1, asphere |
| 2 | 0.811 | 0.61 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 6.128 | 1.06 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.090 | 0.13 | air | asphere |
| 7 | 6.366 | 0.95 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.516 | 1.433913 | air | asphere |
| 9 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.587 | -1.83382E-04 | -8.43488E-05 | 0 | 0 |
| 2 | -0.409 | 1.987E-01 | -3.36079E-01 | -2.47935E-02 | -7.52185E-04 |
| 5 | 16.317 | 9.42936E-02 | 2.14734E-02 | 1.82138E-02 | -8.49038E-02 |
| 6 | 0 | 1.45045E-01 | -1.48681E-03 | -1.24179E-03 | 2.79708E-05 |
| 7 | 0 | 5.05761E-02 | -3.23424E-02 | -3.13264E-04 | -2.09067E-03 |
| 8 | 0 | 8.01524E-02 | 1.49181E-02 | -1.72602E-04 | 9.04664E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0067 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.22 | mm | 0.0244 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 1.43 for the last distance. There the rays do not meet: they come together 1.4339
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- Rays in the inner 75 percent of the aperture meet within 1.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.

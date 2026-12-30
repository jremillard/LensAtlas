# Wide-angle lens, 5 elements, 2.99 mm, f/2.48

- lens: US12487435B2/embodiment-6
- source: US12487435B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.48
- half_field_deg: 45.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 5
elements and 10 aspheric surfaces. The focal length is 2.99 mm at f/2.48, with a half field of 45.45
degrees.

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
- Half field: 45.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.199 | air | stop |
| 2 | 0.948 | 0.37 | 1.545 / 56 | element 1, asphere |
| 3 | 2.997 | 0.039 | air | asphere |
| 4 | 128.96 | 0.194 | 1.671 / 19.2 | element 2, asphere |
| 5 | 7.772 | 0.264 | air | asphere |
| 6 | -3.622 | 0.201 | 1.661 / 20.4 | element 3, asphere |
| 7 | -4.662 | 0.299 | air | asphere |
| 8 | -2.811 | 0.612 | 1.545 / 56 | element 4, asphere |
| 9 | -0.834 | 0.29 | air | asphere |
| 10 | -1.437 | 0.282 | 1.545 / 56 | element 5, asphere |
| 11 | 2.1 | 0.421 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.82259 | 2.4001E-02 | 1.9428E+00 | -1.9209E+01 | 1.3215E+02 | -6.5352E+02 | 2.2209E+03 | -4.8062E+03 |
| 3 | -92.051 | 3.6441E-01 | -4.8711E+00 | 4.3347E+01 | -2.9008E+02 | 1.2302E+03 | -3.1889E+03 | 4.8171E+03 |
| 4 | 100 | -4.91E-02 | 1.7989E+00 | -2.2802E+01 | 2.056E+02 | -1.1926E+03 | 4.5295E+03 | -1.0725E+04 |
| 5 | 35.057 | 5.992E-02 | 4.8735E+00 | -6.2046E+01 | 5.0616E+02 | -2.3884E+03 | 6.3846E+03 | -8.359E+03 |
| 6 | 35.491 | -1.7062E-01 | -2.2949E+00 | 2.9482E+01 | -2.0017E+02 | 6.8956E+02 | -5.5367E+02 | -3.7564E+03 |
| 7 | 7.5355 | -2.4083E-01 | 4.3558E-02 | -6.4155E-01 | 6.1821E+00 | -2.2568E+01 | 4.6094E+01 | -4.9587E+01 |
| 8 | 1.0554 | -1.4321E-01 | 2.486E-03 | 4.699E-02 | 2.4199E-01 | -3.2272E-01 | 1.5835E-01 | -3.709E-02 |
| 9 | -2.6826 | -4.381E-02 | -2.0478E-01 | 5.1713E-01 | -4.233E-01 | 2.0829E-01 | -1.1181E-01 | 5.7916E-02 |
| 10 | -10.792 | -2.0516E-01 | 1.9696E-01 | -6.489E-02 | -1.191E-02 | 1.9052E-02 | -7.71E-03 | 1.621E-03 |
| 11 | -27.644 | -7.971E-02 | -2.72E-03 | 5.1052E-02 | -5.352E-02 | 2.8983E-02 | -9.26E-03 | 1.743E-03 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 5.8003E+03 | -2.9558E+03 | 0 |
| 3 | -3.8483E+03 | 1.307E+03 | 0 |
| 4 | 1.4258E+04 | -8.0002E+03 | 0 |
| 5 | 2.2353E+03 | 3.6174E+03 | 0 |
| 6 | 1.1731E+04 | -1.0564E+04 | 1.4799E+02 |
| 7 | 2.3212E+01 | -2.743E+00 | 0 |
| 8 | 5.126E-03 | -5.6E-04 | 0 |
| 9 | -1.701E-02 | 1.95E-03 | 0 |
| 10 | -1.8E-04 | 8.41E-06 | 0 |
| 11 | -1.8E-04 | 7.54E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

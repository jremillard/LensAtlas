# Miniature camera lens, 5 elements, 2.749 mm, f/2.02

- lens: US11914105B2/embodiment-3
- source: US11914105B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.749
- f_number: 2.02
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.749 mm at f/2.02, with a half field
of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop in the patent, stop |
| 2 | 1.342 | 0.549 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 4.106 | 0.25 | air | 2 in the patent, asphere |
| 4 | 3.33 | 0.245 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 2.593 | 0.175 | air | 4 in the patent, asphere |
| 6 | -2.961 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -8.747 | 0.026 | air | 6 in the patent, asphere |
| 8 | 30.241 | 0.672 | 1.545 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -0.843 | 0.169 | air | 8 in the patent, asphere |
| 10 | 2.659 | 0.32 | 1.545 / 55.81 | 9 in the patent, element 5, asphere |
| 11 | 0.668 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.339 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.1824 | -1.1048E-01 | 5.4683E-01 | -5.4765E+00 | 2.5693E+01 | -6.8886E+01 | 9.5836E+01 | -5.4612E+01 |
| 3 | -12.799 | -9.6949E-02 | -3.418E-01 | 1.3419E+00 | -6.8765E+00 | 1.8249E+01 | -2.5855E+01 | 1.5319E+01 |
| 4 | -34.445 | -1.7575E-01 | -1.2568E+00 | 7.3851E+00 | -5.108E+01 | 2.236E+02 | -6.2594E+02 | 1.0963E+03 |
| 5 | -57.21 | 3.0762E-01 | -2.3927E+00 | 9.4154E+00 | -2.9465E+01 | 6.7325E+01 | -1.0596E+02 | 1.1493E+02 |
| 6 | 4.8892 | 1.1606E-02 | -3.5699E-01 | 6.8355E-01 | 1.0205E+01 | -3.3247E+01 | 2.3202E+01 | 4.2634E+01 |
| 7 | 9.9994 | 5.2827E-01 | -4.4206E+00 | 1.1288E+01 | -7.9301E+00 | -1.3484E+01 | 3.3009E+01 | -2.9346E+01 |
| 8 | 38.822 | 8.6993E-01 | -5.3005E+00 | 1.4338E+01 | -2.1481E+01 | 1.8347E+01 | -7.406E+00 | -6.0409E-01 |
| 9 | -1.0168 | 5.3438E-01 | -8.2335E-01 | 1.0751E+00 | -1.6606E+00 | 2.3684E+00 | -1.9983E+00 | 9.2907E-01 |
| 10 | -86.999 | -2.5383E-01 | -1.5369E-01 | 4.0933E-01 | -3.0508E-01 | 1.3525E-01 | -4.0859E-02 | 8.2501E-03 |
| 11 | -4.8981 | -2.6018E-01 | 2.0254E-01 | -1.0994E-01 | 3.4163E-02 | -2.3137E-03 | -2.4346E-03 | 9.2918E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | -1.0698E+03 | 4.4117E+02 |
| 5 | -8.2027E+01 | 2.9956E+01 |
| 6 | -8.0045E+01 | 3.8078E+01 |
| 7 | 1.2467E+01 | -2.0913E+00 |
| 8 | 1.7368E+00 | -4.7846E-01 |
| 9 | -2.2959E-01 | 2.4607E-02 |
| 10 | -9.811E-04 | 5.0524E-05 |
| 11 | -1.357E-04 | 7.1554E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.749 | mm | 0.011 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

# Miniature camera lens, 5 elements, 5.14 mm, f/2.88

- lens: US8427569B2/example-9
- source: US8427569B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.14 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.741 | 0.91 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -15.045 | 0.02 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 47.638 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.776 | 0.51 | air | asphere |
| 6 | -7.76 | 0.49 | 1.632 / 23.4 | element 3, asphere |
| 7 | -5.471 | 0.52 | air | asphere |
| 8 | -3.544 | 0.87 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.465 | 0.44 | air | asphere |
| 10 | -2.939 | 0.45 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 3.241 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.380602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.056578 | -3.8384E-03 | -2.4813E-03 | -2.6675E-03 | 5.6963E-05 | 4.584E-04 | -9.606E-04 |
| 2 | -30 | 8.392E-03 | 3.4618E-03 | 1.9778E-04 | -6.1346E-03 | -8.6245E-03 | 6.8234E-03 |
| 4 | -30.01 | 9.2225E-03 | 4.5646E-02 | -2.8388E-02 | 9.2717E-03 | -2.8557E-03 | -1.2337E-03 |
| 5 | -1.8989 | 2.416E-02 | 6.2322E-02 | -4.2455E-02 | 5.2383E-02 | -1.3455E-02 | -6.436E-04 |
| 6 | 10.151 | -4.6549E-02 | -2.1802E-02 | 3.8611E-02 | -9.2703E-03 | -3.1188E-02 | 2.2473E-02 |
| 7 | 3.2195 | -2.8557E-02 | 5.8197E-03 | 1.3286E-03 | -6.1585E-04 | 3.0164E-04 | -4.6265E-05 |
| 8 | 1.1099 | -3.1386E-02 | 1.4448E-02 | -3.4807E-03 | -3.3301E-04 | 2.5191E-04 | -2.9777E-06 |
| 9 | -2.8409 | -3.903E-02 | 1.196E-02 | -1.7698E-03 | 2.9007E-04 | -2.9318E-05 | 1.1551E-06 |
| 10 | -1.6643 | -2.8402E-02 | 1.0087E-02 | -4.5069E-04 | -1.6285E-04 | 2.5189E-05 | -1.105E-06 |
| 11 | -23.016 | -3.4067E-02 | 5.1715E-03 | -6.7018E-04 | 6.051E-05 | -4.9001E-06 | 2.4886E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.38 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 3.528 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.

# Miniature camera lens, 5 elements, 4.81 mm, f/2.88

- lens: US8427569B2/example-3
- source: US8427569B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.81 mm at f/2.88.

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
| 1 | 1.792 | 0.78 | 1.5447 / 56.2 | element 1, asphere |
| 2 | 57.549 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 15.461 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.544 | 0.41 | air | asphere |
| 6 | 6.186 | 0.36 | 1.632 / 23.4 | element 3, asphere |
| 7 | 8.531 | 0.64 | air | asphere |
| 8 | -9.117 | 1.06 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.182 | 0.4 | air | asphere |
| 10 | -2.455 | 0.45 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 2.057 | 0.56 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.496782 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.2828 | 1.8157E-03 | 3.6321E-03 | 2.5085E-03 | 3.6227E-04 | 1.534E-03 | 1.5062E-04 |
| 2 | 50 | 3.8939E-02 | 1.1307E-02 | 1.7605E-03 | -6.2245E-03 | -2.1671E-02 | 1.7162E-02 |
| 4 | -50 | -8.7875E-03 | 6.4359E-02 | -9.1504E-02 | 2.9139E-02 | -2.4095E-03 | 9.774E-05 |
| 5 | -6.6081 | 1.3885E-02 | 6.9097E-02 | -8.5538E-02 | 4.6544E-02 | -7.7168E-03 | 2.6204E-04 |
| 6 | -7.6395 | -6.3122E-02 | 1.8164E-03 | 9.0117E-03 | -6.7614E-04 | 5.0409E-03 | -3.8787E-03 |
| 7 | -19.178 | -4.3032E-02 | -1.0803E-03 | -1.8993E-03 | 5.2273E-03 | 1.4113E-03 | -1.0676E-03 |
| 8 | -1.542 | -1.3389E-02 | 1.0698E-02 | -4.8204E-03 | -2.9713E-04 | 5.4057E-04 | -7.2497E-05 |
| 9 | -3.602 | -3.8865E-02 | 1.9925E-02 | -1.8305E-03 | -4.0295E-05 | -9.1416E-05 | 1.5057E-05 |
| 10 | -14.109 | -2.9404E-02 | 9.6542E-03 | -4.2471E-04 | -1.6082E-04 | 2.3786E-05 | -1.0116E-06 |
| 11 | -13.938 | -2.4657E-02 | 4.7086E-03 | -7.9679E-04 | 7.9104E-05 | -3.2046E-06 | 1.5825E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 3.528 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.

# Miniature camera lens, 5 elements, 5.673 mm, f/2.8

- lens: US7965454B2/example-7
- source: US7965454B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.673
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens and small-size
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.673 mm at f/2.8.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.117 | 0.83 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -10.718 | 0.02 | air | asphere |
| 3 | infinity | 0.065 | air | stop |
| 4 | 6.584 | 0.326 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.041 | 0.625 | air | asphere |
| 6 | -4.849 | 0.555 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -3.134 | 0.628 | air | asphere |
| 8 | -2.531 | 0.907 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.488 | 0.764 | air | asphere |
| 10 | -6.064 | 0.45 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 2.87 | 0.829 | air | asphere |
| 12 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.15774 | 1.2623E-03 | 1.5096E-03 | -1.2604E-03 | -7.892E-04 | 2.3414E-03 | -1.1426E-03 |
| 2 | -3.9157 | 4.6401E-02 | -2.6258E-02 | -1.2016E-02 | 5.7931E-02 | -6.0714E-02 | 2.0234E-02 |
| 4 | -30 | -1.6032E-03 | 5.9117E-03 | 1.3271E-03 | -1.9584E-02 | 2.6067E-02 | -1.4915E-02 |
| 5 | -3.4811 | -8.1243E-03 | 3.9713E-02 | 7.6648E-03 | -6.252E-02 | 7.8022E-02 | -3.342E-02 |
| 6 | 15.153 | -2.3998E-02 | 2.5203E-02 | -3.1287E-02 | 5.4715E-02 | -3.3934E-02 | 1.1349E-02 |
| 7 | 3.596 | -3.8212E-03 | 1.0828E-02 | -4.5987E-03 | 8.2107E-03 | -3.2772E-03 | 9.6076E-04 |
| 8 | -6.901 | -5.2359E-02 | 9.0282E-03 | 9.5207E-04 | -1.3095E-03 | 9.0252E-04 | -1.6162E-04 |
| 9 | -3.4824 | -5.5914E-02 | 1.8374E-02 | -5.9403E-03 | 1.0535E-03 | 1.6468E-04 | -4.1647E-05 |
| 10 | -7.0177 | -2.5267E-02 | 1.3295E-03 | 8.7644E-04 | -1.6695E-04 | 1.3419E-05 | -4.4088E-07 |
| 11 | -14.952 | -3.1634E-02 | 5.3687E-03 | -1.0529E-03 | 1.431E-04 | -1.1165E-05 | 3.8192E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.673 | mm | 0.0227 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.303 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Image height 3.508 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, distance to the image.

# Miniature camera lens, 4 elements, 5.842 mm, f/2.88

- lens: US7688523B2/example-8
- source: US7688523B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.842
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens". It has 4
elements and 8 aspheric surfaces. The focal length is 5.842 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.781 | 1.4 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -2.958 | 0.3 | air | asphere |
| 4 | -5.603 | 0.44 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.902 | 0.75 | air | asphere |
| 6 | 2.978 | 0.72 | 1.632 / 23.4 | element 3, asphere |
| 7 | 4.997 | 0.98 | air | asphere |
| 8 | 2.369 | 0.8 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.832 | 0.8 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.53288 | -1.8069E-02 | -4.9616E-03 | -1.7656E-03 | 0 | 0 |
| 3 | -5.3138 | -3.4073E-02 | 8.5916E-03 | -2.966E-03 | 0 | 0 |
| 4 | 10.081 | -6.815E-03 | 4.2222E-02 | -1.3918E-02 | 2.1307E-03 | 0 |
| 5 | 1.5342 | -4.1071E-02 | 4.064E-02 | -1.5348E-02 | 4.1368E-03 | -5.4236E-04 |
| 6 | -4.5664 | -6.0623E-03 | 2.3874E-03 | -7.4945E-04 | 1.1809E-04 | -4.843E-06 |
| 7 | -29.079 | -2.2034E-03 | 1.0584E-03 | -4.2759E-04 | 6.6074E-05 | -3.9E-07 |
| 8 | -5.4077 | -5.2344E-02 | 4.949E-04 | 4.5722E-04 | 1.7745E-05 | -2.718E-06 |
| 9 | -3.8618 | -3.7068E-02 | 3.5887E-03 | -3.1961E-04 | 2.7088E-05 | -1.157E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.842 | mm | 0.0234 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.7101 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.

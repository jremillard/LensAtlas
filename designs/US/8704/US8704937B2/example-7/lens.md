# Miniature camera lens, 4 elements, 2.535 mm, f/2.8

- lens: US8704937B2/example-7
- source: US8704937B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.535
- f_number: 2.8
- half_field_deg: 44.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.535 mm at f/2.8, with a half field of 44.58 degrees.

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
- Half field: 44.579 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.092 | air | stop |
| 2 | 6.031 | 0.53 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -2.083 | 0.438 | air | asphere |
| 4 | -1.454 | 0.23 | 1.63469 / 23.87 | element 2, asphere |
| 5 | 125.535 | 0.05 | air | asphere |
| 6 | 11.893 | 0.961 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -0.922 | 0.05 | air | asphere |
| 8 | 0.976 | 0.4 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.546 | 1.373 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -53.418 | -1.5314E-01 | 1.2338E-01 | -1.2635E+00 | 1.9425E+00 | 0 | 0 |
| 3 | 3.9305 | -1.1838E-01 | -8.6798E-02 | 2.7931E-01 | -1.5761E-01 | 0 | 0 |
| 4 | -21.904 | -7.5775E-01 | 8.3104E-01 | 1.2245E-02 | -2.8656E-01 | 1.4898E-02 | 0 |
| 5 | -90 | -2.5978E-01 | 2.371E-01 | 2.7824E-02 | -1.1726E-01 | 2.4754E-02 | 0 |
| 6 | 90 | -1.8336E-01 | 3.7154E-01 | -3.6666E-01 | 2.1927E-01 | -6.1543E-02 | 0 |
| 7 | -2.0701 | -1.3205E-01 | 2.5582E-01 | -2.9782E-01 | 2.2015E-01 | -5.688E-02 | 0 |
| 8 | -6.6714 | -6.9521E-02 | -4.2778E-02 | 5.4614E-02 | -2.7266E-02 | 7.4122E-03 | -9.931E-04 |
| 9 | -2.7099 | -1.546E-01 | 8.6956E-02 | -3.5678E-02 | 9.5859E-03 | -1.4857E-03 | 9.2969E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.535 | mm | 0.0101 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.579 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

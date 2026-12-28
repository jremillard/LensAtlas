# Infrared lens, 5 elements, 5.09 mm, f/1.34

- lens: US9488807B2/embodiment-9
- source: US9488807B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.09
- f_number: 1.34
- half_field_deg: 30.5
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.09 mm at f/1.34, with a half field of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air | stop |
| 2 | 2.524 | 1.515 | 1.537 / 55.9 | element 1, asphere |
| 3 | 4.73 | 0.098 | air | asphere |
| 4 | 2.125 | 0.391 | 1.62 / 23.5 | element 2, asphere |
| 5 | 2.213 | 0.787 | air | asphere |
| 6 | -51.694 | 1.08 | 1.527 / 55.7 | element 3, asphere |
| 7 | -64.437 | 0.093 | air | asphere |
| 8 | 14.678 | 0.988 | 1.527 / 55.7 | element 4, asphere |
| 9 | -1.78 | 0.265 | air | asphere |
| 10 | -3.789 | 0.761 | 1.527 / 55.7 | element 5, asphere |
| 11 | 2.178 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.5248 | 2.0864E-02 | -4.6964E-03 | 5.4524E-03 | -2.9531E-03 | 7.9809E-04 | -9.3135E-05 | 2.6713E-06 |
| 3 | 4.6255 | -7.2859E-02 | 4.2474E-02 | -2.0222E-02 | 5.7903E-03 | -9.645E-04 | 6.3257E-05 | -1.6303E-06 |
| 4 | -3.9322 | -3.7434E-02 | 2.7607E-03 | 1.6733E-02 | -2.076E-02 | 1.119E-02 | -2.8952E-03 | 2.8747E-04 |
| 5 | -10.954 | 9.3992E-02 | -1.033E-01 | 7.6195E-02 | -3.9783E-02 | 1.4617E-02 | -3.2325E-03 | 3.3052E-04 |
| 6 | 20 | -4.7087E-02 | 4.3505E-02 | -7.1116E-02 | 6.2992E-02 | -3.1851E-02 | 8.7172E-03 | -9.8108E-04 |
| 7 | 90 | 1.1566E-01 | -1.7255E-01 | 8.5062E-02 | -2.3767E-02 | 4.2325E-03 | -4.4326E-04 | 2.0452E-05 |
| 8 | -52.218 | 1.6423E-01 | -1.3734E-01 | 6.548E-02 | -2.4799E-02 | 6.7083E-03 | -1.0278E-03 | 6.3692E-05 |
| 9 | -16.068 | -6.9133E-02 | 1.5409E-01 | -1.0109E-01 | 3.1564E-02 | -5.1816E-03 | 4.2672E-04 | -1.3768E-05 |
| 10 | -90 | -5.4566E-02 | 2.9719E-02 | -1.9377E-02 | 6.7369E-03 | -1.1439E-03 | 9.4003E-05 | -3.0202E-06 |
| 11 | -0.51117 | -1.0946E-01 | 4.218E-02 | -1.5686E-02 | 3.7821E-03 | -5.3369E-04 | 3.9926E-05 | -1.2268E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.09 | mm | 0.0204 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.13 | mm | 0.065 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 31.95 | mm | 0.256 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -510.62 | mm | 4.08 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

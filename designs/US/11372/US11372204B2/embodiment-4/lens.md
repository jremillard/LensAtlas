# Miniature camera lens, 6 elements, 7.47 mm, f/2.2

- lens: US11372204B2/embodiment-4
- source: US11372204B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 2.2
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 7.47 mm at f/2.2, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9 | air | stop |
| 2 | 1.871 | 1.527 | 1.545 / 56.1 | element 1, asphere |
| 3 | -10.327 | 0.154 | air | asphere |
| 4 | -24.253 | 0.21 | 1.669 / 19.5 | element 2, asphere |
| 5 | 4.793 | 0.899 | air | asphere |
| 6 | -5.61 | 0.23 | 1.669 / 19.5 | element 3, asphere |
| 7 | -21.251 | 0.373 | air | asphere |
| 8 | -4.765 | 0.24 | 1.669 / 19.5 | element 4, asphere |
| 9 | -2.756 | 0.073 | air | asphere |
| 10 | -2.18 | 0.25 | 1.544 / 56 | element 5, asphere |
| 11 | 44.117 | 0.83 | air | asphere |
| 12 | -4.001 | 0.78 | 1.66 / 20.4 | element 6, asphere |
| 13 | -3.186 | 0.217 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.22178 | -2.7574E-03 | 4.7826E-03 | -4.6271E-03 | 2.0615E-03 | -4.1632E-04 | 0 | 0 |
| 3 | 27.081 | 5.511E-02 | -5.1929E-02 | 2.4863E-02 | -6.0959E-03 | 6.1482E-04 | 0 | 0 |
| 4 | -14.721 | 1.069E-01 | -1.1998E-01 | 2.7101E-02 | 3.3503E-02 | -2.1403E-02 | 3.8079E-03 | 0 |
| 5 | -19.031 | 1.0162E-01 | -7.1727E-02 | -5.237E-02 | 1.104E-01 | -5.4378E-02 | 8.4099E-03 | 0 |
| 6 | 18.436 | 1.9488E-01 | -4.4289E-01 | 5.5522E-01 | -9.0423E-01 | 1.2949E+00 | -1.1512E+00 | 4.0754E-01 |
| 7 | 90 | 2.4316E-01 | -6.5093E-01 | 7.1475E-01 | -8.0633E-01 | 5.8255E-01 | -2.168E-01 | 3.9168E-02 |
| 8 | 4.161 | 2.1707E-01 | -2.0307E+00 | 6.535E+00 | -1.5702E+01 | 2.1154E+01 | -1.386E+01 | 3.4891E+00 |
| 9 | -84.948 | -1.3551E-01 | -8.5844E-01 | 2.8855E+00 | -4.7694E+00 | 4.5527E+00 | -2.1231E+00 | 3.5528E-01 |
| 10 | -32.635 | -2.3694E-01 | -4.095E-01 | 2.6169E+00 | -4.0129E+00 | 2.6771E+00 | -7.0132E-01 | 2.1885E-02 |
| 11 | -59.564 | -5.6532E-02 | 2.5291E-01 | -4.2967E-01 | 3.969E-01 | -2.2518E-01 | 7.4158E-02 | -1.0881E-02 |
| 12 | -37.67 | -5.0018E-02 | 1.0129E-01 | -1.0867E-01 | 6.1516E-02 | -1.963E-02 | 3.428E-03 | -2.5344E-04 |
| 13 | -7.1773 | -3.7371E-02 | 3.0433E-02 | -1.7714E-02 | -4.6926E-04 | 3.2792E-03 | -1.0733E-03 | 1.1577E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.0299 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.46 | mm | 0.0917 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.33 | mm | 0.0746 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.17 | mm | 0.137 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

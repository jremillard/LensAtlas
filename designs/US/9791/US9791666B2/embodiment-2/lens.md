# Miniature camera lens, 4 elements, 3.51 mm, f/2.4

- lens: US9791666B2/embodiment-2
- source: US9791666B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.4
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.51 mm at f/2.4, with a half field of 19 degrees.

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
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.398 | 0.813 | 1.53 / 55.8 | element 1, asphere |
| 2 | -3.568 | -0.047 | air | asphere |
| 3 | infinity | 0.129 | air | stop |
| 4 | -4.665 | 0.85 | 1.661 / 20.4 | element 2, asphere |
| 5 | 8.525 | 0.563 | air | asphere |
| 6 | -20.111 | 0.413 | 1.661 / 20.4 | element 3, asphere |
| 7 | -27.39 | 0.182 | air | asphere |
| 8 | -2.009 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | -75.682 | 0.3 | air | asphere |
| 10 | infinity | 0.1 | 1.517 / 64.2 |  |
| 11 | infinity | 0.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.7056 | 9.3732E-02 | -9.5139E-02 | 2.2981E-01 | -6.5664E-01 | 8.2958E-01 | -4.3758E-01 |
| 2 | 14.07 | 1.263E-01 | -2.2282E+00 | 1.69E+01 | -6.3639E+01 | 1.1801E+02 | -8.5044E+01 |
| 4 | 11.603 | 4.1519E-02 | -7.9395E-01 | 6.9E+00 | -2.6885E+01 | 5.1295E+01 | -3.7711E+01 |
| 5 | -22.115 | -3.3952E-02 | 5.2885E-02 | 3.1853E-02 | -9.0983E-02 | 3.0947E-02 | 5.6204E-01 |
| 6 | 50 | -4.3708E-01 | 2.3043E-01 | -4.1803E+00 | 1.4933E+01 | -2.9411E+01 | 2.2608E+01 |
| 7 | 44.313 | -2.467E-01 | 2.0865E-01 | -1.838E+00 | 4.8926E+00 | -5.4362E+00 | 2.2789E+00 |
| 8 | -2.6612 | -2.2959E-01 | 1.9465E-01 | -7.0578E-01 | 2.4729E+00 | -2.9474E+00 | 1.1273E+00 |
| 9 | -1 | -1.9906E-01 | -1.3209E-01 | 6.9158E-01 | -9.3177E-01 | 5.7729E-01 | -1.4861E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -117.16 | mm | 0.937 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

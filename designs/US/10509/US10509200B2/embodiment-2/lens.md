# Miniature camera lens, 5 elements, 3.63 mm, f/1.88

- lens: US10509200B2/embodiment-2
- source: US10509200B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.63
- f_number: 1.88
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 11 aspheric surfaces. The focal
length is 3.63 mm at f/1.88, with a half field of 42.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.308 | air | stop |
| 2 | 1.609 | 0.602 | 1.545 / 56 | element 1, asphere |
| 3 | 6.633 | 0.089 | air | asphere |
| 4 | 16.584 | 0.238 | 1.661 / 20.3 | element 2, asphere |
| 5 | 4.26 | 0.319 | air | asphere |
| 6 | 4.211 | 0.381 | 1.544 / 56 | element 3, asphere |
| 7 | 8.497 | 0.469 | air | asphere |
| 8 | 85.666 | 0.587 | 1.544 / 56 | element 4, asphere |
| 9 | -1.492 | 0.291 | air | asphere |
| 10 | -4.987 | 0.429 | 1.544 / 56 | element 5, asphere |
| 11 | 1.507 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.362 | air |  |
| 14 | -23.948 | 0 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15051 | 5.9503E-03 | -3.6034E-02 | 1.4283E-01 | -3.4991E-01 | 3.5661E-01 | -1.4064E-01 | 0 |
| 3 | 8.9108 | -1.5746E-01 | 1.4805E-01 | -8.6791E-02 | 3.855E-02 | -4.7985E-02 | 1.3146E-02 | 0 |
| 4 | 90 | -2.6017E-01 | 5.605E-01 | -5.0162E-01 | 2.2136E-01 | -3.8581E-02 | 0 | 0 |
| 5 | -14.697 | -1.2868E-01 | 4.275E-01 | -3.0089E-01 | 8.5946E-02 | -2.3237E-03 | 0 | 0 |
| 6 | -1.3923 | -1.6797E-01 | -7.2832E-02 | 5.6635E-01 | -1.0663E+00 | 9.2201E-01 | -2.9634E-01 | 0 |
| 7 | 33.069 | -1.1654E-01 | -1.8535E-01 | 4.7463E-01 | -6.043E-01 | 3.7446E-01 | -8.3484E-02 | 0 |
| 8 | -99 | 7.3317E-02 | -1.7097E-01 | 6.4352E-02 | 5.6812E-02 | -8.5982E-02 | 3.8716E-02 | -5.8099E-03 |
| 9 | -5.9206 | 5.5391E-02 | -1.3173E-01 | 8.3581E-02 | -1.9263E-02 | 3.5472E-04 | 4.9971E-04 | -5.7696E-05 |
| 10 | 2.7243 | -1.4263E-01 | -7.2846E-03 | 5.6243E-02 | -2.4267E-02 | 4.7191E-03 | -4.5225E-04 | 1.7423E-05 |
| 11 | -9.8219 | -1.1479E-01 | 5.8933E-02 | -2.0092E-02 | 4.2718E-03 | -5.8384E-04 | 4.7571E-05 | -1.7052E-06 |
| 14 | -99 | 1.9569E-03 | -6.252E-05 | -1.2374E-05 | 7.6107E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.75 | mm | 0.07 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.88 | mm | 0.119 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.08 | mm | 0.0166 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
- Surface 14 is the curved aspheric image surface (R -23.948), not a lens surface; the image lies on
  it.

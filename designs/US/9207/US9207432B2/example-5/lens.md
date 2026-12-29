# Miniature camera lens, 5 elements, 3.912 mm

- lens: US9207432B2/example-5
- source: US9207432B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.912
- f_number: 2.4
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.912 mm.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.40768 | 0.522 | 1.535 / 56.3 | element 1, asphere |
| 3 | 15.07152 | 0.087 | air | asphere |
| 4 | -5.342 | 0.206 | 1.634 / 23.8 | element 2, asphere |
| 5 | 27.67127 | 0.366 | air | asphere |
| 6 | -39.76745 | 0.382 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.95738 | 0.223 | air | asphere |
| 8 | -0.97863 | 0.198 | 1.614 / 25.6 | element 4, asphere |
| 9 | -1.05381 | 0.547 | air | asphere |
| 10 | -39.93006 | 0.973 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.15327 | 0.349 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2090458 | -1.8093115E-03 | -1.5276355E-02 | -5.3581141E-02 | 2.9743617E-02 | 2.7917265E-02 | -1.5778524E-01 | 0 |
| 3 | 0 | -1.8694638E-02 | -7.1313105E-02 | 6.9892753E-04 | -1.2616625E-01 | 4.0422806E-02 | 3.7327853E-02 | 0 |
| 4 | -6.6482034 | 1.2130866E-01 | -8.0366786E-02 | 7.5568247E-02 | -5.5056141E-02 | -5.0416695E-02 | 1.2789176E-01 | 0 |
| 5 | 84.293931 | 1.9368012E-01 | -4.2265608E-02 | 1.5651505E-01 | 1.1759901E-02 | 1.152484E-01 | -1.7324732E-01 | 0 |
| 6 | 0 | -5.3908649E-02 | -5.4619219E-02 | 5.6407796E-02 | 4.3192537E-02 | -1.7673078E-02 | 7.9957518E-02 | -6.0751676E-02 |
| 7 | 0.614148 | 3.7279874E-02 | -2.634792E-02 | -3.413529E-02 | 1.3869914E-02 | -1.9312685E-02 | 3.0018023E-02 | 0 |
| 8 | -1.81923315 | 1.2513876E-01 | -1.9666419E-02 | 7.6553848E-02 | -1.0262331E-01 | 3.0357205E-02 | 1.6099871E-02 | -1.1055942E-02 |
| 9 | -0.68143331 | 1.4411273E-01 | -8.5274684E-03 | 5.3503088E-02 | 8.438079E-03 | -9.0759685E-03 | -4.5817979E-03 | 1.4438454E-03 |
| 10 | 619.04073 | -2.1398202E-01 | 7.1065388E-02 | -2.284596E-02 | 1.8991543E-03 | 1.4529685E-03 | 2.8961256E-04 | -1.0250804E-04 |
| 11 | -8.7284915 | -7.2405841E-02 | 2.1664946E-02 | -4.5921856E-03 | 2.1140092E-04 | 7.6780048E-05 | -1.0194932E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.912 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.883 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

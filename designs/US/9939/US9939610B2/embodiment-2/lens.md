# Wide-angle lens, 5 elements, 0.901 mm, f/2.08

- lens: US9939610B2/embodiment-2
- source: US9939610B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.901
- f_number: 2.08
- half_field_deg: 106
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 5 elements and 7 aspheric surfaces. The
focal length is 0.901 mm at f/2.08, with a half field of 106 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 106 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.6524 | 0.6 | 1.7725 / 49.6 | element 1 |
| 2 | 3.3646 | 2.4238 | air |  |
| 3 | -38.5061 | 0.6 | 1.5336 / 56.2 | element 2, asphere |
| 4 | 1.3082 | 1.2662 | air | asphere |
| 5 | 7.9711 | 1.4044 | 1.82115 / 24.1 | element 3, asphere |
| 6 | -5.2988 | 1.6153 | air | asphere |
| 7 | infinity | 0.0563 | air | stop |
| 8 | 2.251 | 0.5 | 1.6345 / 23.9 | element 4, asphere |
| 9 | 0.9928 | 2.1033 | 1.5336 / 56.2 | element 5, asphere |
| 10 | -1.8309 | 1.3452 | air | asphere |
| 11 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -109.248 | -9.57053E-04 | -6.69898E-04 | 1.6932E-04 | -1.63976E-05 | 3.68253E-07 | 0 | 0 |
| 4 | -0.663502 | -2.53233E-02 | -2.5191E-03 | 8.84882E-04 | -3.87419E-04 | 3.4907E-06 | 0 | 0 |
| 5 | 1.7458 | 4.60358E-05 | 8.96602E-05 | -9.23349E-05 | -2.74031E-06 | -3.42497E-06 | 0 | 0 |
| 6 | -2.5259 | 1.57165E-03 | -3.2828E-04 | -1.65913E-04 | -7.25004E-06 | 5.19458E-06 | 0 | 0 |
| 8 | 0.572001 | 1.08381E-02 | -3.16155E-02 | 8.46368E-03 | 1.18491E-02 | -6.31041E-05 | 0 | 0 |
| 9 | -0.208296 | 2.44004E-01 | -8.31894E-01 | 1.68507E+00 | -2.26001E+00 | 1.19147E+00 | 3.44757E-01 | -4.38893E-01 |
| 10 | -1.57275 | 2.38155E-02 | -1.10219E-03 | 4.56091E-03 | -6.2458E-04 | 4.65049E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9012 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.8618 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

# Miniature camera lens, 4 elements, 4.09 mm, f/2.4

- lens: US8885270B2/table-6
- source: US8885270B2
- example: TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens
system, imaging optical device, and digital appliance". It has 4 elements and 8 aspheric surfaces.
The focal length is 4.09 mm at f/2.4, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 34.5 degrees.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.063 | 0.593 | 1.54470 / 56.2 | element 1, asphere |
| 3 | -13.004 | 0.05 | air | asphere |
| 4 | 2.569 | 0.288 | 1.63200 / 23.4 | element 2, asphere |
| 5 | 1.324 | 0.964 | air | asphere |
| 6 | 79.139 | 0.899 | 1.54470 / 56.2 | element 3, asphere |
| 7 | -2.581 | 0.592 | air | asphere |
| 8 | 1.758 | 0.51 | 1.54470 / 56.2 | element 4, asphere |
| 9 | 1.032 | 0.7 | air | asphere |
| 10 | infinity | 0.145 | 1.51630 / 64.1 | filter or cover glass |
| 11 | infinity | 0.360249 | air |  |
| 12 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.35079 | 5.4384E-03 | -9.3758E-03 | 6.7299E-03 | 3.3136E-03 | 0 | 0 | 0 |
| 3 | 7.2675 | 4.5938E-02 | -7.0962E-02 | 9.1426E-02 | -2.4161E-02 | 0 | 0 | 0 |
| 4 | -7.493 | -4.4538E-02 | -4.1307E-02 | 7.5935E-02 | -8.6915E-04 | -1.554E-02 | 0 | 0 |
| 5 | -2.9139 | -1.764E-02 | 2.6285E-02 | -2.5742E-02 | 4.59E-02 | -1.9641E-02 | 0 | 0 |
| 6 | -6898.1 | 2.0614E-02 | -1.5379E-02 | 1.2847E-02 | -4.065E-03 | 4.6243E-04 | 0 | 0 |
| 7 | -5.7775 | -6.6796E-02 | 5.6108E-02 | -3.5663E-02 | 1.647E-02 | -3.2403E-03 | 4.8988E-05 | 3.8618E-05 |
| 8 | -9.2343 | -1.3915E-01 | 3.2207E-02 | -2.9637E-03 | 5.5955E-04 | -1.5757E-04 | 1.4149E-05 | 0 |
| 9 | -3.9719 | -8.6033E-02 | 2.8001E-02 | -7.4526E-03 | 1.3072E-03 | -1.2455E-04 | 4.7834E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table gives no distance from the cover glass to the image. The 2.86 in its last row is the
  effective radius of that surface. The image plane is where the rays on the axis meet.

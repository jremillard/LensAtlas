# Miniature camera lens, 5 elements, 3.848 mm

- lens: US9335515B2/example-2
- source: US9335515B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.848
- f_number: 2.8
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.848 mm.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.75161 | 0.439 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.25931 | 0.412 | air | asphere |
| 4 | -23.22209 | 0.208 | 1.65 / 21.4 | element 2, asphere |
| 5 | 7.92927 | 0.445 | air | asphere |
| 6 | -86.14692 | 0.25 | 1.65 / 21.4 | element 3, asphere |
| 7 | -201.27697 | 0.247 | air | asphere |
| 8 | -3.30462 | 0.385 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.14727 | 0.688 | air | asphere |
| 10 | 4.96226 | 0.224 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.11332 | 0.691 | air | asphere |
| 12 | infinity | 0.25 | 1.516 / 64.1 |  |
| 13 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.5365021 | 1.1285882E-01 | -4.8017018E-02 | 3.2599614E-02 | -2.0024485E-02 | 1.8442589E-03 | 6.4026671E-03 |
| 3 | -37.699323 | 1.7079236E-02 | 9.4313965E-03 | -3.4179879E-02 | 2.7074502E-02 | -7.6783689E-03 | 3.4033187E-03 |
| 4 | 12.358635 | 1.4322795E-02 | -6.4003076E-03 | 4.8296732E-02 | -6.4369897E-02 | 6.204132E-02 | -2.0492381E-02 |
| 5 | 44.108619 | 2.7309842E-02 | -2.2229977E-02 | 2.1612405E-02 | -2.2130193E-02 | 2.0921631E-02 | -1.9451429E-03 |
| 6 | 0 | -2.5035469E-02 | -3.962156E-02 | 4.7274098E-02 | -4.0215712E-02 | 5.2917427E-03 | 0 |
| 7 | 0 | -4.5920268E-02 | -2.9968978E-02 | 1.5822161E-02 | -5.8763666E-03 | 1.0830125E-03 | 0 |
| 8 | 5.4061055 | 1.4809347E-04 | 7.8501346E-03 | -3.0527999E-02 | 2.633091E-02 | -6.4243635E-03 | 1.232065E-03 |
| 9 | -2.9385782 | -2.8351978E-02 | 3.4943114E-02 | -1.6109962E-02 | 5.2752503E-03 | -7.7346909E-04 | 6.195305E-05 |
| 10 | -157.77152 | -1.2809318E-02 | -6.4722711E-03 | 1.686762E-03 | -6.8141909E-05 | -9.5279539E-06 | 6.4772926E-07 |
| 11 | -5.1076959 | -3.4979884E-02 | 4.6500731E-03 | -9.1617816E-04 | 1.0554039E-04 | -1.0018056E-05 | 3.3228184E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.848 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.106 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

# Miniature camera lens, 4 elements, 5.086 mm, f/2.8

- lens: US8605195B2/example-4
- source: US8605195B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.086
- f_number: 2.8
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens system,
image-taking device provided with an image-taking lens system, and portable terminal provided with
an image-taking device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.086 mm at
f/2.8, with a half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.672 | 0.747 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -8.303 | -0.039 | air | asphere |
| 3 | infinity | 0.139 | air | stop |
| 4 | -6.343 | 0.401 | 1.632 / 23.4 | element 2, asphere |
| 5 | 6.928 | 0.735 | air | asphere |
| 6 | -2.575 | 1.53 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.289 | 0.358 | air | asphere |
| 8 | -3.218 | 0.5 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 2.763 | 0.685 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.514286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.43621 | 5.2489E-03 | -2.672E-02 | 2.8548E-02 | -3.0336E-02 | 0 | 0 |
| 2 | -50 | 2.4124E-02 | -3.7816E-02 | -2.3718E-02 | 1.2532E-02 | 0 | 0 |
| 4 | -50 | 1.132E-01 | -4.5423E-02 | -2.445E-02 | 6.1165E-02 | -1.7268E-02 | 0 |
| 5 | -25.694 | 1.3699E-01 | -1.8304E-02 | 1.1632E-02 | 1.2867E-02 | 2.391E-02 | 0 |
| 6 | 1.6704 | -3.9931E-02 | -5.3281E-02 | 5.6912E-02 | -5.3272E-02 | 1.0669E-02 | 0 |
| 7 | -3.9432 | -1.113E-01 | 5.8456E-02 | -2.9063E-02 | 9.4954E-03 | -1.1296E-03 | 0 |
| 8 | -1.4244 | -6.3293E-02 | 2.1853E-02 | -8.0112E-04 | -4.6267E-04 | 6.872E-05 | -2.9564E-06 |
| 9 | -22.197 | -5.4411E-02 | 1.3155E-02 | -2.3016E-03 | 2.2512E-04 | -1.0325E-05 | 1.8137E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.086 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.7 deg | 3.528 | mm | 0.0706 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

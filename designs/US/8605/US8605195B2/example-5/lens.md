# Miniature camera lens, 4 elements, 3.294 mm, f/2.8

- lens: US8605195B2/example-5
- source: US8605195B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.294
- f_number: 2.8
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens system,
image-taking device provided with an image-taking lens system, and portable terminal provided with
an image-taking device". It has 4 elements and 8 aspheric surfaces. The focal length is 3.294 mm at
f/2.8, with a half field of 34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.378 | 0.571 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -6.37 | 0 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -50.422 | 0.33 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.523 | 0.445 | air | asphere |
| 6 | -2.536 | 0.893 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -0.704 | 0.126 | air | asphere |
| 8 | -2.649 | 0.45 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 1.161 | 0.49 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.506504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.56202 | -5.2445E-03 | -7.0419E-02 | 1.0623E-01 | -2.9497E-01 | 0 | 0 |
| 2 | 7.5595 | 2.774E-02 | -3.5539E-02 | -7.4147E-01 | 9.5343E-01 | 0 | 0 |
| 4 | 50 | 1.712E-01 | -6.5756E-02 | -5.446E-01 | 1.0906E+00 | -6.3113E-01 | 0 |
| 5 | 4.0363 | 1.6733E-01 | 1.2182E-01 | -4.887E-01 | 1.5244E+00 | -1.5559E+00 | 0 |
| 6 | -0.20214 | -9.533E-02 | -1.332E-01 | 4.4773E-01 | -6.5022E-01 | 5.5041E-01 | 0 |
| 7 | -3.7041 | -3.6731E-01 | 4.2581E-01 | -4.961E-01 | 3.715E-01 | -1.1363E-01 | 0 |
| 8 | -38.577 | -2.3817E-01 | 1.4388E-01 | -1.8988E-02 | -1.8428E-02 | 8.3604E-03 | -1.1331E-03 |
| 9 | -11.076 | -1.3205E-01 | 7.3334E-02 | -3.2747E-02 | 8.7685E-03 | -1.3833E-03 | 9.9176E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.294 | mm | 0.0132 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.4 deg | 2.268 | mm | 0.0454 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

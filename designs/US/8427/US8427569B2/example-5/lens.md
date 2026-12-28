# Miniature camera lens, 5 elements, 5.31 mm, f/2.88

- lens: US8427569B2/example-5
- source: US8427569B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.31
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.31 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.08 | 0.92 | 1.5891 / 61.1 | element 1, asphere |
| 2 | -19.374 | 0.03 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 10.834 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.647 | 0.52 | air | asphere |
| 6 | -3.96 | 0.49 | 1.583 / 30 | element 3, asphere |
| 7 | -3.278 | 0.5 | air | asphere |
| 8 | -4.546 | 0.85 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -2.015 | 0.74 | air | asphere |
| 10 | -4.033 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 3.565 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.328016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.011341 | -6.1902E-03 | -1.8797E-03 | -4.3872E-03 | 8.0988E-04 | 3.3843E-04 | -6.8958E-04 |
| 2 | 30 | -7.476E-03 | 1.9458E-03 | -2.1306E-04 | -6.3155E-03 | -2.6654E-03 | 2.1493E-03 |
| 4 | 30 | -4.0856E-04 | 3.6637E-02 | -2.0027E-02 | 1.3836E-03 | -3.2676E-03 | 7.3296E-05 |
| 5 | -1.4484 | 2.5927E-02 | 4.6724E-02 | -1.8136E-02 | 1.8011E-02 | -7.8087E-03 | 2.9395E-04 |
| 6 | -4.1502 | -3.9354E-02 | 7.8876E-03 | 1.7539E-02 | 8.4865E-04 | -3.6872E-03 | 2.9159E-03 |
| 7 | -1.2813 | -1.3758E-02 | 5.3762E-03 | 3.8944E-03 | 1.4077E-03 | 2.9753E-05 | -4.1054E-04 |
| 8 | -10.909 | -7.9294E-03 | -4.648E-04 | 4.2122E-04 | -3.2719E-06 | -7.1697E-06 | 6.2492E-06 |
| 9 | -5.3073 | -3.1125E-02 | 1.1291E-02 | -2.3761E-03 | 2.9418E-04 | -2.0198E-06 | -4.0849E-07 |
| 10 | -3.8554 | -3.6045E-02 | 9.0364E-03 | -4.1276E-04 | -1.4394E-04 | 2.7236E-05 | -1.4636E-06 |
| 11 | -23.488 | -2.7845E-02 | 5.0532E-03 | -7.1653E-04 | 6.2568E-05 | -3.8441E-06 | 1.4353E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.33 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 3.528 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.

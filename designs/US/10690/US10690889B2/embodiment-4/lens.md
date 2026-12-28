# Miniature camera lens, 5 elements, 5.076 mm, f/2.264

- lens: US10690889B2/embodiment-4
- source: US10690889B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.076
- f_number: 2.264
- half_field_deg: 23.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 5.076 mm at
f/2.26, with a half field of 23.99 degrees.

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
- Half field: 23.9939 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop |
| 2 | 2.695825204 | 0.858 | 1.5441 / 56.0637 | element 1, asphere |
| 3 | -1.968725823 | 0.106 | air | asphere |
| 4 | -1.908157719 | 0.35 | 1.66099 / 20.3809 | element 2, asphere |
| 5 | -6.884546967 | 0.03 | air | asphere |
| 6 | -12.09173308 | 0.35 | 1.5146 / 56.5244 | element 3, asphere |
| 7 | 8.899542256 | 0.286 | air | asphere |
| 8 | 2.726599853 | 0.382 | 1.5839 / 29.8775 | element 4, asphere |
| 9 | 6.423181412 | 1.689 | air | asphere |
| 10 | -3.414326815 | 0.389 | 1.5441 / 56.0637 | element 5, asphere |
| 11 | 4.605872502 | 0.111 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.13 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -20.09471 | 9.593745E-02 | -1.759403E-01 | 1.812936E-01 | -1.703315E-01 | 9.407315E-02 | -2.570523E-02 | 2.744544E-03 |
| 3 | -3.643716 | -5.911787E-02 | 2.047004E-01 | -3.319491E-01 | 2.820468E-01 | -1.367698E-01 | 3.604152E-02 | -3.988306E-03 |
| 4 | -2.140148 | -6.068142E-02 | 5.603119E-01 | -9.486122E-01 | 9.036805E-01 | -4.95266E-01 | 1.442476E-01 | -1.73699E-02 |
| 5 | -89.99999 | -4.111764E-01 | 1.561216E+00 | -2.566435E+00 | 2.385657E+00 | -1.204994E+00 | 2.883033E-01 | -2.182951E-02 |
| 6 | 85.90596 | -4.118792E-01 | 1.661715E+00 | -2.926805E+00 | 2.940174E+00 | -1.651272E+00 | 4.787677E-01 | -5.640435E-02 |
| 7 | -64.04519 | -1.731405E-01 | 2.494109E-01 | -4.623479E-01 | 5.504008E-01 | -3.901614E-01 | 1.526062E-01 | -2.602498E-02 |
| 8 | 2.697702 | -2.383311E-01 | 1.992464E-01 | -2.966243E-01 | 3.746156E-01 | -2.67206E-01 | 9.825622E-02 | -1.520797E-02 |
| 9 | -73.46183 | -2.9642E-02 | 7.290499E-02 | -1.29112E-01 | 2.353614E-01 | -1.903936E-01 | 7.623978E-02 | -1.116311E-02 |
| 10 | -49.56248 | -4.576107E-01 | 4.498254E-01 | -4.290746E-01 | 2.78768E-01 | -1.048129E-01 | 1.998991E-02 | -1.256039E-03 |
| 11 | -83.56292 | -2.10958E-01 | 1.297259E-01 | -6.630354E-02 | 2.049982E-02 | -2.352083E-03 | -2.74886E-04 | 6.710715E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0761 | mm | 0.0203 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.22915 | mm | 0.0178 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.07354 | mm | 0.0326 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.8739 | mm | 0.079 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.76815 | mm | 0.0621 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.53163 | mm | 0.0283 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- The heading prints f/HEP = 1.8, but the text gives HEP = 2.242 mm, which is F/2.264; at F/1.8 the
  edge ray misses a surface, so F/2.264 is used.
- **Doubtful value** `f_element2` (calculated -4.10874): focal lengths are computed at the patent's
  555 nm reference wavelength, the table indices are d-line; at the 555 nm index the element gives
  the printed value.

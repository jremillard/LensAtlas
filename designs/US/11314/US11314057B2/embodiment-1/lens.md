# Miniature camera lens, 6 elements, 3.262 mm, f/1.9

- lens: US11314057B2/embodiment-1
- source: US11314057B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.262
- f_number: 1.9
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−−−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.262 mm at f/1.9, with a half field of 39.35 degrees.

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
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop in the patent, stop |
| 2 | 1.73 | 0.565 | 1.5457 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 2.405 | 0.039 | air | 2 in the patent, asphere |
| 4 | 2.645 | 0.199 | 1.6664 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.565 | 0.16 | air | 4 in the patent, asphere |
| 6 | 11.945 | 0.35 | 1.5457 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 11.798 | 0.089 | air | 6 in the patent, asphere |
| 8 | 21.279 | 0.219 | 1.6664 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 7.178 | 0.107 | air | 8 in the patent, asphere |
| 10 | -14.775 | 0.596 | 1.5457 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -1.113 | 0.984 | air | 10 in the patent, asphere |
| 12 | -12.98 | 0.203 | 1.5137 / 56.26 | 11 in the patent, element 6, asphere |
| 13 | 1.712 | 0.348 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.17 | 13 in the patent |
| 15 | infinity | 0.431 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12614 | 1.6394E-04 | 4.7775E-02 | -1.3474E-01 | 3.3155E-01 | -3.8717E-01 | 2.2287E-01 | -3.2178E-02 |
| 3 | -21.162 | -1.7382E-01 | 4.338E-01 | -4.5212E-01 | 4.7808E-01 | -2.2228E-01 | -1.6616E-01 | -2.5923E-01 |
| 4 | -8.0834 | -3.4119E-01 | 6.8154E-01 | -4.295E-01 | -3.1921E-02 | 3.8611E-02 | -2.2083E-01 | -8.826E-02 |
| 5 | -1.3939 | -1.4083E-01 | 5.8737E-01 | -9.1157E-01 | 1.461E+00 | -2.2435E+00 | 1.8046E+00 | -4.2331E-01 |
| 6 | 202.12 | -1.4078E-01 | -7.0794E-02 | 2.59E-01 | -1.0921E+00 | 1.4966E+00 | -1.1906E+00 | -2.844E-01 |
| 7 | 48.382 | -2.4644E-01 | -2.6544E-01 | 1.2593E+00 | -2.8124E+00 | 2.5904E+00 | -1.1133E+00 | 1.0575E-01 |
| 8 | -379.32 | -4.4377E-01 | 1.2896E-01 | 1.3267E-01 | 4.7162E-01 | -2.113E+00 | 2.0896E+00 | -5.6553E-01 |
| 9 | 28.435 | -2.7982E-01 | 2.3468E-02 | 3.1939E-01 | -4.2062E-01 | 1.8024E-01 | -2.6259E-02 | 1.5089E-03 |
| 10 | 114.83 | -1.6871E-02 | -8.3754E-02 | -5.3207E-02 | 3.2511E-01 | -3.8424E-01 | 1.6128E-01 | -1.7645E-02 |
| 11 | -1.6226 | -4.0758E-02 | -1.7795E-02 | -9.9979E-02 | 1.5065E-01 | -9.2708E-02 | 1.9945E-02 | 4.4519E-04 |
| 12 | 28.53 | -2.8036E-01 | 1.0833E-01 | 2.1913E-03 | -1.5977E-02 | 4.4E-03 | -4.6727E-04 | 1.4613E-05 |
| 13 | -7.6483 | -1.8036E-01 | 1.0762E-01 | -4.5041E-02 | 1.3634E-02 | -2.6832E-03 | 2.7417E-04 | -9.3092E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.262 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.35 deg | 2.72 | mm | 0.0544 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 2 of the 4 materials are known glasses
  or plastics that have this index for green light (546 to 555 nm), and none fits the d line. For
  example, 1.5183 is the glass or plastic with 1.51633 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.

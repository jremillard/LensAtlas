# Miniature camera lens, 6 elements, 4.339 mm, f/2

- lens: US10871630B2/embodiment-2
- source: US10871630B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.339
- f_number: 2
- half_field_deg: 38.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.339 mm at f/2, with a half field of
38.99 degrees.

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
- Half field: 38.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.243 | air | stop in the patent, stop |
| 2 | 1.986 | 0.338 | 1.5957 / 38 | 1 in the patent, element 1, asphere |
| 3 | 4.226 | 0.058 | air | 2 in the patent, asphere |
| 4 | 4.289 | 0.633 | 1.5314 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 20.19 | 0.038 | air | 4 in the patent, asphere |
| 6 | 5.09 | 0.235 | 1.6448 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.448 | 0.221 | air | 6 in the patent, asphere |
| 8 | 6.982 | 0.517 | 1.5042 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -10.362 | 0.486 | air | 8 in the patent, asphere |
| 10 | -3.89 | 0.408 | 2.0995 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -8.763 | 0.143 | air | 10 in the patent, asphere |
| 12 | 1.65 | 1.142 | 1.547 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.419781 | 0.44 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.434 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.024281 | -1.6126034E-02 | -5.729444E-03 | -1.7291768E-02 | 1.3629076E-02 | -8.901931E-03 | 5.136218E-03 | -1.84E-03 |
| 3 | 8.3193 | -1.8755434E-02 | -4.9541655E-02 | 3.2845918E-02 | 3.838163E-03 | -1.2608622E-02 | 4.720242E-03 | -1.306139E-03 |
| 4 | 4.1682 | 2.3274837E-02 | -2.9985994E-02 | 1.1995116E-02 | 4.1864856E-02 | -2.7677756E-02 | -1.397665E-03 | 1.77375E-03 |
| 5 | -388.14 | -2.8494684E-02 | 1.4502692E-02 | -1.3685338E-01 | 7.0109691E-02 | 1.564057E-02 | -1.305399E-02 | 8.62E-04 |
| 6 | 0.19945 | -1.2817551E-01 | -2.696794E-03 | -3.9896256E-02 | -3.4402239E-02 | 8.6417812E-02 | -3.1367949E-02 | 1.913335E-03 |
| 7 | -10.412 | -1.5775921E-02 | 4.2259009E-02 | -1.2900001E-01 | 1.9600877E-01 | -1.2990113E-01 | 3.2573046E-02 | 9.39609E-04 |
| 8 | -98.208 | 1.1624776E-02 | -1.0850127E-02 | 6.8773614E-02 | -5.7396141E-02 | -3.509835E-03 | 2.4468309E-02 | -8.95E-03 |
| 9 | -677.48 | -4.567156E-03 | -8.1556225E-02 | 1.2604503E-01 | -9.6262427E-02 | 4.2646416E-02 | -6.640056E-03 | -3.37E-04 |
| 10 | -22.977 | 1.3156402E-01 | -2.8844211E-01 | 3.9605316E-01 | -4.3754137E-01 | 3.0516369E-01 | -1.16E-01 | 1.7607352E-02 |
| 11 | -13.785 | -9.3125101E-02 | 2.1017922E-01 | -2.6326232E-01 | 1.7435179E-01 | -6.5172857E-02 | 1.2673731E-02 | -9.97E-04 |
| 12 | -17.654 | -9.3125101E-02 | 3.158491E-02 | -3.369585E-03 | -1.88119E-05 | 3.89567E-05 | 2.64004E-06 | -6.08E-07 |
| 13 | -4.7482 | -1.3616473E-01 | 1.5535441E-02 | -2.699091E-03 | 1.83E-04 | 3.22E-06 | -5.32E-07 | -1.6E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.339 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.99 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.

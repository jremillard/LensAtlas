# Miniature camera lens, 5 elements, 3.398 mm, f/2.2

- lens: US9772473B2/embodiment-2
- source: US9772473B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.398
- f_number: 2.2
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.398 mm at f/2.2, with a half field of
40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.32399 | 0.526 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 355.53042 | 0.048 | air | 2 in the patent, asphere |
| 4 | -6.55181 | 0.209 | 1.6397 / 23.53 | 3 in the patent, element 2, asphere |
| 5 | 7.80198 | 0.312 | air | 4 in the patent, asphere |
| 6 | 14.8934 | 0.215 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | 9.69845 | 0.381 | air | 6 in the patent, asphere |
| 8 | -4.68363 | 0.551 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -1.05516 | 0.416 | air | 8 in the patent, asphere |
| 10 | -2.36387 | 0.3 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.77356 | 0.38 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.376 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.7911E-02 | 2.5431E-02 | -1.2792E-01 | -1.7725E-03 | 6.3301E-02 | 5.067E-02 | -3.7296E-01 |
| 3 | 0 | -4.4912E-02 | -5.6503E-02 | 6.3064E-02 | -1.9455E-01 | -1.7115E-01 | 3.6001E-02 | 2.0336E-01 |
| 4 | 0 | 7.9233E-02 | 8.9081E-02 | -4.5298E-02 | -9.0888E-02 | -9.4864E-02 | 1.4091E-02 | 3.3084E-01 |
| 5 | 70.744 | 1.0782E-01 | 3.1113E-02 | 5.8667E-02 | 1.1929E-01 | -2.3499E-01 | -2.5205E-01 | 4.3843E-01 |
| 6 | 117.71 | -2.8027E-01 | 2.5389E-02 | -8.7283E-02 | 3.4021E-04 | 3.0528E-01 | 3.8505E-01 | -5.4463E-01 |
| 7 | 93.813 | -1.9537E-01 | -5.4123E-02 | 2.4909E-02 | 5.9591E-02 | 5.4918E-02 | 4.7985E-02 | -2.8041E-02 |
| 8 | 12.084 | 1.434E-02 | -1.2626E-02 | -3.8186E-02 | 4.0802E-03 | 2.9598E-03 | 1.6856E-03 | 2.7792E-03 |
| 9 | -3.6624 | -6.4987E-02 | 9.4751E-02 | -4.2001E-02 | 6.8207E-03 | -8.7852E-04 | 5.3131E-04 | -2.0015E-04 |
| 10 | -3.9477 | -4.3255E-02 | 1.4072E-02 | 7.3052E-04 | -3.2464E-04 | -2.0455E-05 | -6.4815E-06 | 2.1743E-06 |
| 11 | -15.889 | -6.1925E-02 | 1.8415E-02 | -4.778E-03 | 5.8024E-04 | -4.1232E-05 | -7.1163E-07 | 6.3085E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.398 | mm | 0.0136 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.441 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.535 | mm | 0.0443 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -44.176 | mm | 0.353 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.376 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.847 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.2 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.06223): the printed height may be that of the image sensor,
  or a rounded field angle.

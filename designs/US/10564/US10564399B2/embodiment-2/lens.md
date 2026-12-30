# Miniature camera lens, 6 elements, 4.289 mm, f/2

- lens: US10564399B2/embodiment-2
- source: US10564399B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.289
- f_number: 2
- half_field_deg: 39.31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.289 mm at f/2, with a half field of 39.31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.166 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.64 | 0.228 | 1.390763 / 69 | element 1, asphere |
| 2 | 3.122 | 0.032 | air | asphere |
| 3 | 2.804 | 0.921 | 1.637201 / 57.82 | element 2, asphere |
| 4 | 19.348 | 0.121 | air | asphere |
| 5 | 7.111 | 0.238 | 1.679277 / 23.31 | element 3, asphere |
| 6 | 3.047 | 0.214 | air | asphere |
| 7 | 8.571 | 0.223 | 2.03215 / 55.8 | element 4, asphere |
| 8 | -225.756 | 0.636 | air | asphere |
| 9 | -2.775 | 0.368 | 1.619438 / 40 | element 5, asphere |
| 10 | -7.214 | 0.041 | air | asphere |
| 11 | 1.915 | 0.732 | 2.077083 / 55.7 | element 6, asphere |
| 12 | 1.975406 | 0.776 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.34682 | -2.7606919E-02 | 8.509044E-03 | -1.1110929E-02 | 1.0178904E-02 | -6.718295E-03 | 4.850381E-03 | -9.32953E-04 |
| 2 | 5.715 | -2.530766E-02 | -4.528157E-02 | 3.8356043E-02 | 2.427151E-03 | -1.1850416E-02 | 5.256035E-03 | -4.020677E-03 |
| 3 | 2.4306 | 1.9108329E-02 | -4.7074336E-02 | 2.552782E-03 | 3.8096499E-02 | -2.7812169E-02 | 2.31505E-04 | 1.642164E-03 |
| 4 | -2171.7 | -3.4000188E-02 | 2.075544E-02 | -1.2321196E-01 | 7.0507979E-02 | 1.0685469E-02 | -1.6036897E-02 | 2.33759E-03 |
| 5 | 28.877 | -1.0390783E-01 | 1.1321976E-02 | -4.5775435E-02 | -3.8221512E-02 | 8.7546056E-02 | -3.1155506E-02 | -1.85125E-04 |
| 6 | -10.788 | -1.0130212E-02 | 2.6039013E-02 | -1.3962641E-01 | 1.9822159E-01 | -1.2892913E-01 | 3.172498E-02 | -1.261215E-03 |
| 7 | -179.45 | 9.280776E-03 | -2.2031183E-02 | 6.1803221E-02 | -5.4771873E-02 | 1.931951E-03 | 2.7001191E-02 | -1.2187746E-02 |
| 8 | 35783 | -3.270579E-03 | -6.9551688E-02 | 1.3014906E-01 | -9.7170922E-02 | 4.215416E-02 | -6.719258E-03 | 1.95731E-05 |
| 9 | -31.788 | 1.5671505E-01 | -2.9611868E-01 | 3.8968381E-01 | -4.3866956E-01 | 3.0551214E-01 | -1.1586693E-01 | 1.796131E-02 |
| 10 | 13.764 | -1.13443E-01 | 2.1188941E-01 | -2.6271801E-01 | 1.7396279E-01 | -6.5220426E-02 | 1.27E-02 | -9.63E-04 |
| 11 | -20.031 | -1.13443E-01 | 3.024225E-02 | -3.243407E-03 | 1.1642E-04 | 4.95E-05 | 1.92E-06 | -1.61E-06 |
| 12 | -20.186 | -1.3897143E-01 | 1.609616E-02 | -2.679019E-03 | 1.76892E-04 | 2.75E-06 | -6.61E-07 | -4.47E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.289 | mm | 0.0172 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11 (-0.113443),
  so one of the two was probably copied by mistake. With the printed numbers rays off the axis do
  not meet in a sharp point. The other lenses of this applicant from the same time have the same
  fault. The number is as printed.

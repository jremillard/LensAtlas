# Miniature camera lens, 6 elements, 3.612 mm, f/1.87

- lens: US11287614B2/embodiment-2
- source: US11287614B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.612
- f_number: 1.87
- half_field_deg: 41.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.612 mm at f/1.87, with a half field
of 41.23 degrees.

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
- Half field: 41.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.059 | air | stop in the patent, stop |
| 2 | 4.408 | 0.292 | 1.5463 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -29.867 | 0.058 | air | 2 in the patent, asphere |
| 4 | 2.158 | 0.251 | 1.6782 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.857 | 0.35 | air | 4 in the patent, asphere |
| 6 | 18.372 | 0.605 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 17.568 | 0.049 | air | 6 in the patent, asphere |
| 8 | 5.724 | 0.288 | 1.6782 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 4.896 | 0.239 | air | 8 in the patent, asphere |
| 10 | 5.662 | 0.496 | 1.5467 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.605 | 0.448 | air | 10 in the patent, asphere |
| 12 | 4.653 | 0.428 | 1.5461 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.051 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.86 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.6539 | -5.7169E-03 | -1.0531E-02 | -1.2472E-01 | 3.0647E-01 | -3.4391E-01 | 1.6375E-01 | -2.5836E-02 |
| 3 | -637.34 | -1.8132E-01 | 3.9768E-01 | -5.1648E-01 | 3.477E-01 | -1.3889E-01 | 4.2099E-02 | -1.1418E-02 |
| 4 | -3.7026 | -3.3545E-01 | 5.3192E-01 | -4.7122E-01 | 6.1916E-02 | 2.3141E-01 | -4.6415E-02 | -4.8887E-02 |
| 5 | -3.1644 | -2.4957E-01 | 3.2477E-01 | -6.7779E-01 | 1.625E+00 | -2.2756E+00 | 1.6083E+00 | -2.9715E-01 |
| 6 | 283.72 | -5.8199E-02 | -1.3495E-01 | 2.9104E-01 | -8.6439E-01 | 1.5552E+00 | -1.4357E+00 | 4.7139E-01 |
| 7 | -11190 | -3.5307E-01 | -1.8279E-01 | 1.1799E+00 | -2.4601E+00 | 2.4641E+00 | -1.1712E+00 | 1.9863E-01 |
| 8 | -280.6 | -5.2565E-01 | 1.815E-01 | 1.0185E-01 | 5.8003E-01 | -1.9008E+00 | 1.8771E+00 | -6.0292E-01 |
| 9 | -42.6 | -3.4304E-01 | 2.7634E-02 | 3.4886E-01 | -4.0913E-01 | 1.8086E-01 | -3.3575E-02 | 9.9721E-03 |
| 10 | 16.303 | -8.4559E-03 | -1.5848E-01 | -6.1279E-02 | 3.2833E-01 | -3.3096E-01 | 1.4029E-01 | -2.1592E-02 |
| 11 | -4.019 | 3.5436E-02 | -2.3415E-02 | -1.0287E-01 | 1.5007E-01 | -7.6742E-02 | 1.7864E-02 | -1.6606E-03 |
| 12 | -104.53 | -3.2184E-01 | 1.3117E-01 | 2.5278E-03 | -1.465E-02 | 4.2998E-03 | -4.9236E-04 | 1.3788E-05 |
| 13 | -5.3107 | -1.7556E-01 | 1.1736E-01 | -4.9909E-02 | 1.3854E-02 | -2.4065E-03 | 2.3571E-04 | -9.8638E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.612 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.23 deg | 3.226 | mm | 0.0645 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.

# Miniature camera lens, 6 elements, 4.447 mm, f/1.75

- lens: US11333852B2/embodiment-1
- source: US11333852B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.447
- f_number: 1.75
- half_field_deg: 41.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.447 mm at f/1.75, with a half field
of 41.58 degrees.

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
- Half field: 41.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.353 | air | stop in the patent, stop |
| 2 | 2.268 | 0.828 | 1.5467 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.22 | 0.225 | air | 2 in the patent, asphere |
| 4 | 4.355 | 0.217 | 1.6781 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.057 | 0.36 | air | 4 in the patent, asphere |
| 6 | -18.448 | 0.554 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.524 | 0.168 | air | 6 in the patent, asphere |
| 8 | -1.752 | 0.21 | 1.6516 / 22.54 | 7 in the patent, element 4, asphere |
| 9 | -35.926 | 0.42 | air | 8 in the patent, asphere |
| 10 | 2.729 | 0.782 | 1.6464 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 26.34 | 0.769 | air | 10 in the patent, asphere |
| 12 | -5.698 | 0.429 | 1.5467 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 3.07 | 0.338 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.179 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.23254 | 4.3088E-03 | 1.5249E-02 | -5.2745E-02 | 7.4746E-02 | -5.9004E-02 | 2.8889E-02 | -8.9192E-03 |
| 3 | -5.8923 | -4.9165E-02 | 7.8649E-02 | -1.9623E-01 | 3.3992E-01 | -3.8297E-01 | 2.6709E-01 | -1.1299E-01 |
| 4 | 7.1268 | -1.4644E-01 | 9.6338E-02 | -3.3132E-01 | 7.7112E-01 | -1.1073E+00 | 9.7921E-01 | -5.2445E-01 |
| 5 | 8.7729 | -1.0986E-01 | 5.233E-02 | -2.7235E-01 | 7.615E-01 | -1.2199E+00 | 1.1535E+00 | -6.3976E-01 |
| 6 | 168.65 | -4.7136E-02 | -1.3175E-02 | 2.8754E-01 | -9.785E-01 | 1.7753E+00 | -1.9817E+00 | 1.3327E+00 |
| 7 | -9.511 | -1.2806E-01 | 1.6606E-01 | -6.1344E-02 | -3.2494E-01 | 7.0701E-01 | -7.0961E-01 | 3.9195E-01 |
| 8 | -14.995 | -1.0068E-01 | 1.8147E-01 | -2.0916E-01 | 1.7738E-01 | -1.1881E-01 | 6.3253E-02 | -2.3814E-02 |
| 9 | -89.477 | -8.6869E-02 | 3.6172E-02 | 2.088E-02 | -4.642E-02 | 3.4055E-02 | -1.2379E-02 | 2.2965E-03 |
| 10 | -20.248 | 3.4508E-02 | -8.5646E-02 | 8.595E-02 | -6.1697E-02 | 2.829E-02 | -8.1855E-03 | 1.4275E-03 |
| 11 | 14.936 | 3.5308E-02 | -5.3426E-02 | 4.1148E-02 | -2.2916E-02 | 8.4302E-03 | -1.9869E-03 | 2.8868E-04 |
| 12 | 0.97364 | -1.0351E-01 | 3.2111E-02 | -6.6847E-03 | 2.0697E-03 | -5.5676E-04 | 8.9562E-05 | -8.1364E-06 |
| 13 | -13.143 | -7.3737E-02 | 2.8133E-02 | -9.3018E-03 | 2.3311E-03 | -4.0709E-04 | 4.6799E-05 | -3.3369E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.4601E-03 | -6.9297E-05 |
| 3 | 2.6884E-02 | -2.7436E-03 |
| 4 | 1.5758E-01 | -2.0343E-02 |
| 5 | 1.906E-01 | -2.3187E-02 |
| 6 | -4.9862E-01 | 7.9979E-02 |
| 7 | -1.1556E-01 | 1.4327E-02 |
| 8 | 5.3784E-03 | -5.4561E-04 |
| 9 | -1.8511E-04 | 1.5856E-06 |
| 10 | -1.3586E-04 | 5.2167E-06 |
| 11 | -2.359E-05 | 8.3103E-07 |
| 12 | 3.9131E-07 | -7.8496E-09 |
| 13 | 1.3273E-07 | -2.233E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.447 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.58 deg | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

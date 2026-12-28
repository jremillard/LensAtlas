# Miniature camera lens, 6 elements, 3.573 mm, f/2

- lens: US11106017B2/embodiment-2
- source: US11106017B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.573
- f_number: 2
- half_field_deg: 39.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of -+++−− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.573 mm at f/2, with a half field of 39.05 degrees.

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
- Half field: 39.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.675 | 0.221 | 1.671 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.206 | 0.046 | air | 2 in the patent, asphere |
| 4 | 1.469 | 0.53 | 1.545 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 11.087 | 0.13 | air | 4 in the patent, asphere |
| 6 | 2.343 | 0.286 | 1.545 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 3.998 | 0.501 | air | 6 in the patent, asphere |
| 8 | -3.716 | 0.365 | 1.762 / 40.1 | 7 in the patent, element 4, asphere |
| 9 | -2.394 | 0.373 | air | 8 in the patent, asphere |
| 10 | -0.832 | 0.241 | 1.636 / 23.97 | 9 in the patent, element 5, asphere |
| 11 | -1.011 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.985 | 0.94 | 1.773 / 49.6 | 11 in the patent, element 6, asphere |
| 13 | 1.72 | 0.728 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4808 | -1.221E-01 | 6.7249E-02 | -7.109E-02 | -2.9155E-02 | 9.0616E-03 | 1.2647E-01 | -9.1426E-02 |
| 3 | -2.5535 | -1.3611E-01 | 2.1618E-01 | -2.2469E-01 | -2.0296E-01 | 2.9186E-01 | 3.1356E-01 | -3.5071E-01 |
| 4 | 0.73843 | -1.8633E-01 | 1.7683E-01 | -1.4311E-01 | -2.0941E-01 | 1.2219E-01 | 3.7648E-01 | -2.8472E-01 |
| 5 | -100 | -1.7679E-01 | 1.5019E-01 | -1.0947E-01 | 7.3645E-02 | -2.147E-03 | -1.4056E-01 | 1.7884E-01 |
| 6 | -1.2685 | -1.6483E-01 | 1.3254E-02 | 8.5498E-05 | 2.5614E-02 | 8.5052E-03 | -8.3043E-02 | 8.045E-02 |
| 7 | 3.9946 | -5.5716E-02 | -9.7346E-02 | -3.0881E-02 | 1.2517E-01 | -9.6452E-02 | -7.8299E-02 | 7.6631E-02 |
| 8 | 0 | -1.2476E-01 | -4.5053E-03 | -8.5712E-02 | -1.8024E-02 | 2.2373E-02 | -3.116E-02 | 3.0901E-02 |
| 9 | 3.2138 | -1.0473E-01 | 1.5619E-02 | 1.8441E-02 | -2.7969E-02 | -2.9083E-03 | 6.2548E-03 | 1.8283E-02 |
| 10 | -3.3265 | -1.245E-01 | 3.1034E-02 | -3.5791E-02 | -1.2084E-04 | 1.4362E-02 | -1.5418E-03 | -2.0108E-03 |
| 11 | -3.2308 | 1.1352E-02 | -2.8669E-02 | 7.1496E-03 | 1.508E-03 | 7.9186E-04 | 2.3719E-04 | -2.0186E-04 |
| 12 | -18.773 | -9.8165E-02 | 1.7695E-02 | -1.4332E-04 | 1.3801E-05 | -1.5024E-05 | -2.0637E-05 | 3.7696E-06 |
| 13 | -9.4846 | -4.2552E-02 | 8.5318E-03 | -1.4801E-03 | 1.257E-04 | -2.6917E-06 | -4.0096E-07 | 2.0256E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.573 | mm | 0.0143 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.045 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

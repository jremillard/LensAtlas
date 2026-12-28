# Wide-angle lens, 6 elements, 2.787 mm, f/2.19

- lens: US10983310B2/embodiment-3
- source: US10983310B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.787
- f_number: 2.19
- half_field_deg: 46.87
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 2.787 mm at f/2.19, with a half field of
46.87 degrees.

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
- Half field: 46.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.649 | air | stop in the patent, stop |
| 2 | -11.043 | 0.248 | 1.535 / 56.115 | 1 in the patent, element 1, asphere |
| 3 | 7.42 | 0.046 | air | 2 in the patent, asphere |
| 4 | 130.019 | 0.22 | 1.671 / 19.243 | 3 in the patent, element 2, asphere |
| 5 | -28.901 | 0.028 | air | 4 in the patent, asphere |
| 6 | 1.758 | 0.316 | 1.619 / 63.88 | 5 in the patent, element 3, asphere |
| 7 | -30.482 | 0.753 | air | 6 in the patent, asphere |
| 8 | -2.37 | 0.292 | 1.651 / 21.523 | 7 in the patent, element 4, asphere |
| 9 | -9.007 | 0.117 | air | 8 in the patent, asphere |
| 10 | -4.243 | 0.705 | 1.535 / 56.115 | 9 in the patent, element 5, asphere |
| 11 | -0.867 | 0.032 | air | 10 in the patent, asphere |
| 12 | 1.005 | 0.341 | 1.535 / 56.115 | 11 in the patent, element 6, asphere |
| 13 | 0.548 | 1.22 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.045 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 76.354 | -2.2935E-01 | 2.8809E-01 | -2.0809E-01 | 2.6402E-02 | 4.3007E-02 | 5.8168E-03 | -1.2761E-02 |
| 3 | -390.25 | -3.2505E-01 | 6.2948E-02 | 2.7789E-01 | -2.453E-01 | -6.9982E-02 | 2.251E-01 | -9.8545E-02 |
| 4 | 100 | -2.7185E-02 | -3.8249E-01 | 2.6058E-01 | 2.2435E-01 | -1.5608E-01 | -1.3927E-01 | 9.1123E-02 |
| 5 | 100.01 | 1.4381E-02 | -2.8638E-01 | 9.6583E-02 | 1.2058E-01 | 6.0319E-01 | -1.2287E+00 | 6.1603E-01 |
| 6 | 2.3319 | -1.5881E-01 | 6.6685E-02 | -7.6392E-02 | 3.1174E-01 | -8.7992E-01 | 2.0025E+00 | -1.5298E+00 |
| 7 | -99.945 | 2.447E-02 | 6.6685E-02 | -2.4183E-02 | 4.7145E-02 | 2.8126E-01 | -6.7897E-02 | 1.6162E-01 |
| 8 | 0.22485 | -1.7164E-01 | 3.7417E-02 | 1.2494E-01 | 3.8403E-02 | -1.355E-02 | -4.2391E-02 | 1.2879E-02 |
| 9 | 27.952 | -1.5359E-01 | 1.0264E-01 | -2.4548E-02 | 8.9484E-03 | 5.6102E-03 | 4.7262E-03 | -3.1189E-03 |
| 10 | 7.1932 | 1.2398E-01 | -5.4228E-02 | 1.7421E-02 | 6.6182E-04 | -1.3064E-03 | 2.6768E-04 | 2.5193E-05 |
| 11 | -4.0102 | -6.7653E-02 | 6.3348E-02 | -7.4055E-03 | -2.617E-03 | 4.6845E-04 | 4.808E-04 | -1.8547E-04 |
| 12 | -3.298 | -7.6416E-02 | -4.5555E-04 | 2.1451E-03 | 1.7875E-04 | -3.6971E-05 | -1.0224E-05 | 1.2812E-06 |
| 13 | -2.9163 | -5.895E-02 | 8.2184E-03 | 8.2749E-05 | -2.1691E-04 | 9.4524E-06 | 3.4539E-06 | -3.124E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.787 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.87 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

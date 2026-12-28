# Miniature camera lens, 8 elements, 6.139 mm, f/1.86

- lens: US11971525B2/embodiment-1
- source: US11971525B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.139
- f_number: 1.86
- half_field_deg: 23.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.139 mm at f/1.86, with a half field
of 23.74 degrees.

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
- Half field: 23.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.842 | air | stop in the patent, stop |
| 2 | 1.852 | 0.942 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 33.899 | 0.06 | air | 2 in the patent, asphere |
| 4 | 45.835 | 0.382 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -16.297 | 0.052 | air | 4 in the patent, asphere |
| 6 | -138.728 | 0.241 | 1.6701 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 2.391 | 0.111 | air | 6 in the patent, asphere |
| 8 | 1.741 | 0.283 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 2.496 | 0.215 | air | 8 in the patent, asphere |
| 10 | 10.09 | 0.24 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 3.399 | 0.452 | air | 10 in the patent, asphere |
| 12 | -239.579 | 0.375 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -12.656 | 0.59 | air | 12 in the patent, asphere |
| 14 | 3.422 | 0.24 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 2.63 | 0.46 | air | 14 in the patent, asphere |
| 16 | -18.897 | 0.535 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 12.49 | 0.302 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.378 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.062697 | -9.446E-03 | 2.4453E-03 | 2.3374E-03 | -8.0042E-03 | 7.0261E-03 | -3.5533E-03 | 1.097E-03 |
| 3 | 397.21 | 1.8622E-02 | 2.8016E-03 | -6.9051E-04 | -4.3418E-04 | -1.635E-04 | -2.1986E-05 | 1.7289E-05 |
| 4 | 466.22 | 2.5817E-02 | 1.2349E-03 | -3.3787E-04 | -7.9502E-05 | 1.2613E-04 | 5.6955E-05 | -1.0372E-05 |
| 5 | -647.62 | -2.9752E-02 | 3.4361E-02 | -1.8931E-02 | 1.1171E-02 | -7.6361E-03 | 5.2308E-03 | -2.2503E-03 |
| 6 | 1000 | -1.7944E-02 | 3.0631E-02 | -1.2998E-02 | 1.2962E-02 | -1.8317E-02 | 1.5292E-02 | -7.1679E-03 |
| 7 | 1.1231 | -1.1397E-01 | 7.9562E-02 | -5.0891E-02 | 5.8097E-02 | -8.7859E-02 | 8.0566E-02 | -4.5629E-02 |
| 8 | -0.28459 | -1.5313E-01 | 2.8289E-02 | 1.5846E-02 | 2.149E-03 | -1.0395E-01 | 1.3592E-01 | -7.5889E-02 |
| 9 | -17.459 | 3.069E-02 | -3.2812E-02 | -1.3397E-01 | 7.6175E-01 | -1.7208E+00 | 2.3045E+00 | -1.8402E+00 |
| 10 | -846.06 | -9.8736E-02 | 5.067E-02 | 3.1494E-01 | -7.5248E-01 | 1.2086E+00 | -1.383E+00 | 1.0377E+00 |
| 11 | -50.07 | -4.2466E-02 | 1.7662E-01 | -4.0352E-01 | 1.168E+00 | -2.4716E+00 | 3.4184E+00 | -2.8993E+00 |
| 12 | 1000 | -1.0418E-01 | -5.8519E-02 | 2.5322E-01 | -6.7328E-01 | 1.0506E+00 | -1.0447E+00 | 6.6128E-01 |
| 13 | 84.678 | -9.338E-02 | 3.3945E-02 | -8.9908E-02 | 1.8015E-01 | -2.4099E-01 | 2.0004E-01 | -9.7065E-02 |
| 14 | -50.475 | -1.4587E-01 | 1.2567E-03 | 8.3911E-02 | -2.7577E-01 | 3.3228E-01 | -2.0026E-01 | 6.5946E-02 |
| 15 | -25.74 | -1.9041E-01 | 1.9748E-01 | -2.1642E-01 | 1.0456E-01 | -4.2181E-03 | -1.5202E-02 | 6.1312E-03 |
| 16 | 21.026 | -2.9957E-01 | 4.2802E-01 | -3.7319E-01 | 2.0807E-01 | -7.5643E-02 | 1.8042E-02 | -2.7521E-03 |
| 17 | 28.319 | -2.8732E-01 | 3.253E-01 | -2.6792E-01 | 1.5535E-01 | -6.2191E-02 | 1.6535E-02 | -2.7641E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.0855E-04 | 1.6274E-05 |
| 3 | 4.7623E-08 | 8.8584E-08 |
| 4 | -4.1243E-07 | 4.5565E-07 |
| 5 | 5.0713E-04 | -4.9398E-05 |
| 6 | 1.7991E-03 | -1.879E-04 |
| 7 | 1.4357E-02 | -1.8305E-03 |
| 8 | 2.0702E-02 | -2.3292E-03 |
| 9 | 8.2002E-01 | -1.5658E-01 |
| 10 | -4.3297E-01 | 7.3589E-02 |
| 11 | 1.3611E+00 | -2.6869E-01 |
| 12 | -2.5368E-01 | 4.6198E-02 |
| 13 | 2.4147E-02 | -2.0995E-03 |
| 14 | -1.1336E-02 | 7.944E-04 |
| 15 | -1.0031E-03 | 6.2262E-05 |
| 16 | 2.4592E-04 | -9.8671E-06 |
| 17 | 2.6203E-04 | -1.0721E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.139 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.74 deg | 2.75 | mm | 0.055 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.83505): model chief ray fails near 23.7 deg (program's 2.835
  is not the chief ray); 2.52 at 22 deg is consistent with 2.750.

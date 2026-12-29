# Miniature camera lens, 5 elements, 4.007 mm

- lens: US9207432B2/example-3
- source: US9207432B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.007
- f_number: 2.4
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.007 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21334 | 0.648 | 1.544 / 55.9 | element 1, asphere |
| 2 | 15.38696 | 0.027 | air | asphere |
| 3 | infinity | 0.044 | air | stop |
| 4 | -11.76608 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.71918 | 0.285 | air | asphere |
| 6 | -9.99989 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 7 | -7.42341 | 0.58 | air | asphere |
| 8 | -2.11059 | 0.421 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.13906 | 0.25 | air | asphere |
| 10 | -6.36895 | 0.507 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.78138 | 0.312 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.2332814 | 2.8123464E-01 | -1.3546848E-01 | 1.6455427E-01 | -1.323684E-01 | 1.1375716E-01 | -3.4578044E-02 |
| 2 | -21 | 3.0173843E-02 | 2.3058518E-02 | -8.4566594E-02 | 2.1420549E-01 | -3.8991555E-01 | 2.6462935E-01 |
| 4 | -20.99999 | 8.8527938E-02 | 1.2603194E-02 | -1.338656E-01 | 2.0306461E-01 | -1.8824947E-01 | 1.4414626E-01 |
| 5 | 9 | 3.9010611E-02 | 5.3702546E-01 | -2.4959473E+00 | 6.9957047E+00 | -1.0379952E+01 | 6.8480418E+00 |
| 6 | 9 | -1.087011E-01 | -1.8415387E-01 | 8.195741E-02 | -1.6181153E-01 | 5.2433038E-01 | -8.017817E-01 |
| 7 | 9 | -3.0962616E-02 | -2.0625171E-01 | 3.665323E-01 | -4.7068916E-01 | 3.7153257E-01 | -8.4760207E-02 |
| 8 | 1.7225753 | 3.9554427E-02 | 5.7339612E-02 | -5.407232E-01 | 8.4953845E-01 | -5.7271158E-01 | 1.4967673E-01 |
| 9 | -5.505628 | -2.0224009E-01 | 3.2796965E-01 | -5.0482271E-01 | 4.1469974E-01 | -1.5902757E-01 | 2.2847865E-02 |
| 10 | -21 | -1.004043E-01 | 2.0221498E-02 | 1.2364193E-02 | -6.0221336E-03 | 9.8302117E-04 | -5.7068337E-05 |
| 11 | -14.924314 | -7.4387761E-02 | 2.128163E-02 | -6.7549282E-03 | 1.3453118E-03 | -1.7100034E-04 | 1.1201736E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.007 | mm | 0.016 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.909 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

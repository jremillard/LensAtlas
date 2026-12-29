# Miniature camera lens, 5 elements, 5.11 mm

- lens: US8976466B2/example-3
- source: US8976466B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system and imaging
apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length is 5.11 mm.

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
- Field: image heights up to 3.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 2.467 | 0.76 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -18.189 | 0.14 | air | asphere |
| 4 | 7.242 | 0.31 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.179 | 0.47 | air | asphere |
| 6 | 5.215 | 0.6 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 26.025 | 0.82 | air | asphere |
| 8 | -2.81 | 0.69 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.305 | 0.24 | air | asphere |
| 10 | 7.73 | 0.89 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.519 | 0.86 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.815 | 5.45292E-03 | 1.4472E-03 | 6.89583E-05 | -5.42168E-04 | 0 | 0 |
| 3 | -93.607 | -6.37568E-03 | 2.95462E-02 | -2.3296E-02 | 4.92034E-03 | 0 | 0 |
| 4 | -116.116 | -3.87946E-02 | 6.99601E-02 | -4.86438E-02 | 1.09437E-02 | 0 | 0 |
| 5 | -8.295 | 1.93077E-03 | 4.17066E-02 | -2.63609E-02 | 5.54659E-03 | 0 | 0 |
| 6 | -45.445 | 1.22938E-02 | -1.94574E-02 | 9.77219E-03 | -1.49434E-03 | 0 | 0 |
| 7 | -661.852 | -4.7002E-03 | -2.6008E-03 | -2.84935E-03 | 8.45016E-04 | 0 | 0 |
| 8 | 0.054 | -7.5081E-03 | 8.58817E-03 | -1.65161E-03 | -2.51153E-04 | -3.83267E-05 | 0 |
| 9 | -1.883 | -8.16929E-03 | -3.29436E-03 | 3.2714E-03 | -4.47868E-04 | -4.63228E-06 | 0 |
| 10 | -232.895 | -1.64616E-02 | 1.62192E-03 | 5.08558E-05 | -1.64509E-05 | -3.29742E-07 | 6.89537E-08 |
| 11 | -6.364 | -1.93238E-02 | 2.69864E-03 | -3.00378E-04 | 1.63198E-05 | -3.42117E-07 | -7.20261E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.

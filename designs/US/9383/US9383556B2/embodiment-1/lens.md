# Miniature camera lens, 4 elements, 5.67 mm, f/2.6

- lens: US9383556B2/embodiment-1
- source: US9383556B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.67
- f_number: 2.6
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, imaging
device and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.67
mm at f/2.6, with a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.844 | 0.76 | 1.544 / 55.9 | element 1, asphere |
| 2 | 11.022 | 0.072 | air | asphere |
| 3 | infinity | 0.662 | air | stop |
| 4 | -1.519 | 0.672 | 1.65 / 21.5 | element 2, asphere |
| 5 | -2.416 | 0.05 | air | asphere |
| 6 | -27.204 | 0.743 | 1.583 / 30.2 | element 3, asphere |
| 7 | -3.7 | 1.027 | air | asphere |
| 8 | -3.305 | 1.041 | 1.65 / 21.5 | element 4, asphere |
| 9 | -10.055 | 0.6 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 0.634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6598 | 2.2711E-02 | -1.0369E-02 | 3.1523E-02 | -3.5682E-02 | 2.4398E-02 | -7.5535E-03 | 0 |
| 2 | -90 | 1.4612E-02 | -1.8379E-02 | 2.9984E-02 | -3.1326E-02 | 7.4403E-03 | 0 | -6.0211E-12 |
| 4 | 0.05289 | 8.1879E-02 | 5.78E-02 | -1.6272E-01 | 1.5905E-01 | -6.4696E-02 | 2.8283E-12 | 1.1074E-13 |
| 5 | -39.257 | -1.027E-01 | 2.9585E-01 | -3.3692E-01 | 2.1279E-01 | -7.1204E-02 | 1.0074E-02 | -2.5441E-06 |
| 6 | 51.362 | 1.1822E-01 | -2.8148E-01 | 4.1702E-01 | -3.7219E-01 | 1.8845E-01 | -5.059E-02 | 5.6623E-03 |
| 7 | -37.573 | -1.1371E-01 | 1.0388E-01 | -1.311E-01 | 1.2147E-01 | -6.4204E-02 | 1.7126E-02 | -1.7751E-03 |
| 8 | -2.4763 | 1.7548E-03 | -5.8216E-02 | 3.6556E-02 | -1.1884E-02 | 2.3426E-03 | -2.4472E-04 | 1.0095E-05 |
| 9 | 10.06 | 3.2788E-02 | -5.2572E-02 | 2.8829E-02 | -9.1928E-03 | 1.7151E-03 | -1.7126E-04 | 7.0704E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.67 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.94 | mm | 0.0715 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.26 | mm | 0.0581 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.06 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Corrected misprint:** the aspheric term A10 of surface 5 is 2.1279E-01, not 2.2179E-01; one
  digit is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 1.6, 4.1, 4.6, 5.5 micrometers (rms radius); with the printed value they are
  9.1, 62, 160, 332. No other single wrong digit, sign or power of ten in the table does as well,
  and the printed focal lengths don't depend on this value.

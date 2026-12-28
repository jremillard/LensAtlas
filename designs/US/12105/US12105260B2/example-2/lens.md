# Miniature camera lens, 7 elements, 4.74 mm, f/1.92

- lens: US12105260B2/example-2
- source: US12105260B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 1.92
- half_field_deg: 43.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 4.74 mm at f/1.92, with a
half field of 43.7 degrees.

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
- Half field: 43.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4536 | air | stop in the patent, stop |
| 2 | 1.9355 | 0.5135 | 1.55 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | 3.669 | 0.3623 | air | 2 in the patent, asphere |
| 4 | 4.5593 | 0.24 | 1.67 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 4.5096 | 0.1235 | air | 4 in the patent, asphere |
| 6 | -24.3762 | 0.3998 | 1.55 / 56.11 | 5 in the patent, element 3, asphere |
| 7 | -4.4472 | 0.4112 | air | 6 in the patent, asphere |
| 8 | -3.4134 | 0.3925 | 1.68 / 19.25 | 7 in the patent, element 4, asphere |
| 9 | -9.273 | 0.3003 | air | 8 in the patent, asphere |
| 10 | 674.6646 | 0.45 | 1.61 / 28.31 | 9 in the patent, element 5, asphere |
| 11 | -3.6488 | 0.1 | air | 10 in the patent, asphere |
| 12 | 3.6577 | 0.4941 | 1.67 / 20.37 | 11 in the patent, element 6, asphere |
| 13 | 3.4162 | 0.957 | air | 12 in the patent, asphere |
| 14 | -5.2214 | 0.3798 | 1.62 / 25.92 | 13 in the patent, element 7, asphere |
| 15 | 5.759 | 0.1966 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.37 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2976 | -6.922E-03 | 1.8797E-02 | -6.5978E-02 | 1.2521E-01 | -1.2946E-01 | 6.8384E-02 | -1.0601E-02 |
| 3 | 1.038 | -1.353E-02 | -3.5778E-02 | 1.4301E-01 | -3.2839E-01 | 4.4203E-01 | -3.3504E-01 | 1.2574E-01 |
| 4 | -0.4275 | -9.3508E-02 | 9.9802E-03 | -1.8535E-01 | 5.1592E-01 | -8.0703E-01 | 8.494E-01 | -5.7519E-01 |
| 5 | 3.4679 | -5.5452E-02 | -5.9281E-02 | 1.5631E-01 | -4.6261E-01 | 9.1891E-01 | -1.0465E+00 | 6.8766E-01 |
| 6 | -91.4829 | 3.3688E-02 | 3.405E-03 | 2.258E-02 | -1.5021E-01 | 3.3237E-01 | -3.8953E-01 | 2.5344E-01 |
| 7 | -22.5749 | -2.9809E-02 | 2.3245E-02 | -1.5962E-02 | 8.5374E-02 | -2.6692E-01 | 4.0686E-01 | -3.3914E-01 |
| 8 | 1.8071 | -6.975E-02 | 3.8655E-02 | -1.1014E-01 | 3.2148E-01 | -5.4601E-01 | 5.4663E-01 | -3.2562E-01 |
| 9 | 16.5103 | -6.9448E-02 | -3.54E-02 | 1.2423E-01 | -1.7851E-01 | 1.6399E-01 | -9.7235E-02 | 3.5772E-02 |
| 10 | 72.0476 | 2.6563E-02 | -4.4213E-02 | 5.8923E-02 | -5.6057E-02 | 3.2982E-02 | -1.2338E-02 | 2.8438E-03 |
| 11 | -10.6597 | 2.6215E-02 | -4.7472E-03 | 1.4304E-02 | -1.7224E-02 | 9.3204E-03 | -2.9198E-03 | 5.4765E-04 |
| 12 | 0.445 | -1.6852E-02 | -1.9786E-02 | 1.0506E-02 | -2.9203E-03 | 4.641E-04 | -3.2704E-05 | -1.2425E-06 |
| 13 | -1.2963 | 1.174E-03 | -3.069E-02 | 1.6154E-02 | -4.9877E-03 | 1.0018E-03 | -1.2884E-04 | 1.0144E-05 |
| 14 | 0.1243 | 6.6498E-03 | -2.45E-02 | 9.6657E-03 | -1.4892E-03 | 7.648E-05 | 6.5346E-06 | -1.1681E-06 |
| 15 | -5.468 | -1.4096E-02 | -9.4011E-03 | 3.7642E-03 | -6.6662E-04 | 7.6204E-05 | -6.3863E-06 | 3.8241E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.8453E-03 | 1.6891E-03 |
| 3 | -1.1743E-02 | -3.3928E-03 |
| 4 | 2.2236E-01 | -3.7429E-02 |
| 5 | -2.437E-01 | 3.5704E-02 |
| 6 | -8.2929E-02 | 1.0253E-02 |
| 7 | 1.4833E-01 | -2.6029E-02 |
| 8 | 1.075E-01 | -1.5093E-02 |
| 9 | -7.3165E-03 | 6.2683E-04 |
| 10 | -3.6905E-04 | 2.0786E-05 |
| 11 | -5.7156E-05 | 2.5568E-06 |
| 12 | 3.5792E-07 | -1.6908E-08 |
| 13 | -4.441E-07 | 8.2747E-09 |
| 14 | 6.4066E-08 | -1.274E-09 |
| 15 | -1.4015E-08 | 2.2654E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.79 | mm | 0.0543 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 666 | mm | 5.33 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.89 | mm | 0.0791 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.98 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -426.88 | mm | 3.42 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.7 deg | 4.58 | mm | 0.0916 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated 658.708): index printed to two decimals, printed
  element focal length not reproducible to within tolerance (666 vs 658.7, very weak element).
- **Doubtful values** `f_element4` (calculated -8.16522), `f_element7` (calculated -4.35926): index
  printed to two decimals, printed element focal length not reproducible to within tolerance.
- **Doubtful value** `f_element6` (calculated -431.03): index printed to two decimals, printed
  element focal length not reproducible to within tolerance (very weak element).

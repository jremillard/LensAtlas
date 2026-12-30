# Wide-angle lens, 6 elements, 3.252 mm, f/2.24

- lens: US11803036B2/embodiment-1
- source: US11803036B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.252
- f_number: 2.24
- half_field_deg: 54.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.252 mm at f/2.24, with a half field of
54.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.356 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.646 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.646 | air | printed place of the stop |
| 2 | 8.165 | 0.29 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 2.622 | 0.46 | air | 2 in the patent, asphere |
| 4 | 3.255 | 0.86 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -3.801 | 0.315 | air | 4 in the patent, asphere |
| 6 | 5.705 | 0.262 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.114 | 0.196 | air | 6 in the patent, asphere |
| 8 | 177.161 | 1.08 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.446 | 0.119 | air | 8 in the patent, asphere |
| 10 | 3.672 | 0.34 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 2.031 | 0.539 | air | 10 in the patent, asphere |
| 12 | 1.539 | 0.42 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 0.921 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.487 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -30.679 | 1.9228E-01 | -1.1912E-01 | -1.1322E-02 | 4.7745E-01 | -1.2314E+00 | 1.6098E+00 | -1.1824E+00 |
| 3 | 3.4842 | 2.5792E-01 | 5.1219E-01 | -7.2201E+00 | 4.5366E+01 | -1.6264E+02 | 3.524E+02 | -4.5569E+02 |
| 4 | 1.2885 | 1.7309E-02 | -8.8716E-02 | 1.1579E+00 | -8.073E+00 | 3.0433E+01 | -6.8162E+01 | 9.0124E+01 |
| 5 | 9.9942 | -8.3633E-02 | -3.4914E-01 | 2.7085E+00 | -1.1565E+01 | 2.9413E+01 | -4.6009E+01 | 4.336E+01 |
| 6 | -85.334 | -4.3967E-01 | 1.5139E+00 | -6.2625E+00 | 1.6569E+01 | -2.8921E+01 | 3.3287E+01 | -2.4312E+01 |
| 7 | -99.124 | -2.1878E-01 | 8.8396E-01 | -3.1977E+00 | 6.8844E+00 | -9.4182E+00 | 8.3598E+00 | -4.6622E+00 |
| 8 | 112.89 | -2.6874E-01 | 9.8509E-01 | -2.0271E+00 | 2.6134E+00 | -2.1719E+00 | 1.1694E+00 | -3.9587E-01 |
| 9 | -0.90813 | -4.1695E-02 | 2.9233E-01 | -6.0902E-01 | 7.4883E-01 | -5.8633E-01 | 2.9407E-01 | -8.9843E-02 |
| 10 | 0.39991 | 2.076E-02 | -6.3737E-02 | -3.1258E-02 | 5.3016E-02 | -2.2349E-02 | 9.1108E-04 | 1.7567E-03 |
| 11 | -2.1687 | 2.4303E-02 | -1.5348E-01 | 1.1886E-01 | -5.279E-02 | 1.4809E-02 | -2.6543E-03 | 2.9562E-04 |
| 12 | -10.597 | -1.2963E-01 | -5.5949E-02 | 6.8249E-02 | -2.5E-02 | 4.7991E-03 | -5.1807E-04 | 2.9364E-05 |
| 13 | -4.1672 | -1.25E-01 | 3.5754E-02 | -2.3591E-03 | -1.6564E-03 | 6.2914E-04 | -1.0897E-04 | 1.0429E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.6203E-01 | -7.4847E-02 |
| 3 | 3.2409E+02 | -9.7708E+01 |
| 4 | -6.5162E+01 | 1.9905E+01 |
| 5 | -2.2586E+01 | 4.9953E+00 |
| 6 | 1.0204E+01 | -1.8655E+00 |
| 7 | 1.48E+00 | -2.0284E-01 |
| 8 | 7.6675E-02 | -6.5042E-03 |
| 9 | 1.5042E-02 | -1.0513E-03 |
| 10 | -4.4696E-04 | 3.3308E-05 |
| 11 | -1.8578E-05 | 4.9754E-07 |
| 12 | -6.2516E-07 | -4.5705E-09 |
| 13 | -5.2871E-07 | 1.1072E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.252 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.9 deg | 3.711 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.8358): IH 3.711 is the same nominal sensor half diagonal for
  all embodiments; the printed design does not reproduce it exactly at the stated FOV (or the edge
  ray cannot be traced).
- Corrected on 2026-12-30: the stop is 0.356 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.646 leads there. At half to two thirds of the field the
  light spot is now 8.7 micrometers (rms radius); before, it was 56.

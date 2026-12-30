# Wide-angle lens, 6 elements, 2.851 mm, f/2.24

- lens: US11803036B2/embodiment-4
- source: US11803036B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.851
- f_number: 2.24
- half_field_deg: 55.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 2.851 mm at f/2.24, with a half field of
55.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.492 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.791 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.791 | air | printed place of the stop |
| 2 | 4.387 | 0.299 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 2.186 | 0.703 | air | 2 in the patent, asphere |
| 4 | 3.216 | 0.638 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -3.877 | 0.32 | air | 4 in the patent, asphere |
| 6 | 8.768 | 0.326 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.225 | 0.176 | air | 6 in the patent, asphere |
| 8 | 23.13 | 1.173 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.454 | 0.021 | air | 8 in the patent, asphere |
| 10 | 3.836 | 0.244 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 3.836 | 0.315 | air | 10 in the patent, asphere |
| 12 | 1.202 | 0.329 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 0.689 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.613 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.2568 | 1.3961E-01 | 1.8129E-01 | -1.1675E+00 | 3.4496E+00 | -6.0152E+00 | 6.4641E+00 | -4.1902E+00 |
| 3 | 3.8484 | 3.7473E-01 | -1.763E+00 | 1.0947E+01 | -3.9036E+01 | 8.0196E+01 | -8.4643E+01 | 2.3671E+01 |
| 4 | -1.0247 | 6.6883E-02 | -9.2806E-01 | 7.8557E+00 | -4.2395E+01 | 1.4333E+02 | -3.0648E+02 | 4.0125E+02 |
| 5 | 12.206 | -1.4939E-01 | 8.1105E-02 | 6.8696E-01 | -6.6253E+00 | 2.4169E+01 | -4.8668E+01 | 5.6495E+01 |
| 6 | -92.87 | -3.1935E-01 | -2.2803E-01 | 2.6667E+00 | -1.081E+01 | 2.5153E+01 | -3.6498E+01 | 3.2742E+01 |
| 7 | -96.246 | 1.9893E-02 | -1.0015E+00 | 3.5279E+00 | -7.0918E+00 | 8.9636E+00 | -7.2644E+00 | 3.6933E+00 |
| 8 | 242.8 | -1.8993E-02 | -3.6623E-01 | 1.388E+00 | -2.3235E+00 | 2.2588E+00 | -1.3618E+00 | 5.0386E-01 |
| 9 | -0.80749 | -2.7112E-01 | 7.1454E-01 | -1.0699E+00 | 1.124E+00 | -7.8354E-01 | 3.4956E-01 | -9.5086E-02 |
| 10 | -0.28239 | -1.7454E-01 | 1.3069E-01 | -8.299E-02 | 4.5584E-02 | -2.1622E-02 | 2.3322E-03 | 1.8776E-03 |
| 11 | -1.5526 | 9.5081E-02 | -3.6285E-01 | 4.4384E-01 | -3.12E-01 | 1.3337E-01 | -3.5405E-02 | 5.7199E-03 |
| 12 | -6.5117 | -1.5585E-01 | 2.4354E-02 | -8.5803E-03 | 1.6136E-02 | -9.1373E-03 | 2.4663E-03 | -3.5906E-04 |
| 13 | -2.8944 | -1.9227E-01 | 1.2182E-01 | -5.8472E-02 | 1.9885E-02 | -4.5287E-03 | 6.6758E-04 | -6.1068E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.4997E+00 | -2.2772E-01 |
| 3 | 3.087E+01 | -2.0868E+01 |
| 4 | -2.935E+02 | 9.16E+01 |
| 5 | -3.5469E+01 | 9.3E+00 |
| 6 | -1.6518E+01 | 3.5713E+00 |
| 7 | -1.0764E+00 | 1.3771E-01 |
| 8 | -1.0509E-01 | 9.456E-03 |
| 9 | 1.4283E-02 | -9.0607E-04 |
| 10 | -6.1445E-04 | 5.316E-05 |
| 11 | -5.1579E-04 | 1.9921E-05 |
| 12 | 2.7389E-05 | -8.647E-07 |
| 13 | 3.1543E-06 | -7.034E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.851 | mm | 0.0114 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.1 deg | 3.711 | mm | 0.0742 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.58786): IH 3.711 is the same nominal sensor half diagonal
  for all embodiments; the printed design does not reproduce it exactly at the stated FOV (or the
  edge ray cannot be traced).
- Corrected on 2026-12-30: the stop is 0.492 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.791 leads there.

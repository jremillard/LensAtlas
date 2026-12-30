# Wide-angle lens, 6 elements, 1.551 mm, f/2.4

- lens: US11966016B2/embodiment-4
- source: US11966016B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.551
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.551 mm at f/2.4, with a half field of 60
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.696 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.934 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.934 | air | printed place of the stop |
| 2 | -6.344 | 0.238 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 1.239 | 0.658 | air | 2 in the patent, asphere |
| 4 | 2.025 | 0.69 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.259 | 0.176 | air | 4 in the patent, asphere |
| 6 | 45.714 | 0.308 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.383 | 0.12 | air | 6 in the patent, asphere |
| 8 | -8.567 | 0.761 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.814 | 0.198 | air | 8 in the patent, asphere |
| 10 | -2.043 | 0.522 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.224 | 0.01 | air | 10 in the patent, asphere |
| 12 | 2.766 | 0.275 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | 0.79 | 0.656 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.214 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 34.621 | 9.8954E-01 | -2.4179E+00 | 4.8598E+00 | -6.8541E+00 | 6.194E+00 | -3.2248E+00 | 7.4025E-01 |
| 3 | 1.659 | 1.1727E+00 | 4.0216E-01 | -2.3181E+01 | 1.4889E+02 | -4.5912E+02 | 7.2543E+02 | -4.8832E+02 |
| 4 | -7.0445 | 2.685E-02 | 8.8749E-01 | -1.9748E+01 | 1.7221E+02 | -9.4308E+02 | 2.7578E+03 | -3.4886E+03 |
| 5 | -13.258 | -1.0856E+00 | 1.7529E+00 | -3.6025E+00 | -3.1203E+00 | 2.6892E+01 | -5.1713E+01 | 2.5116E+01 |
| 6 | 200 | -6.0059E-01 | -7.1319E-01 | 2.3476E+00 | -6.4619E+00 | 6.3434E+00 | -7.7516E+00 | 1.0698E+01 |
| 7 | -19.871 | 1.4654E-01 | -1.93E+00 | 7.4112E+00 | -1.5992E+01 | 1.9912E+01 | -1.3497E+01 | 3.8959E+00 |
| 8 | 19.547 | 5.6129E-01 | -2.1336E+00 | 6.472E+00 | -1.1444E+01 | 1.1625E+01 | -6.346E+00 | 1.4419E+00 |
| 9 | -4.8097 | 2.9533E-01 | -1.6758E+00 | 3.5831E+00 | -4.7969E+00 | 4.4581E+00 | -2.4292E+00 | 5.4897E-01 |
| 10 | -40.956 | 1.0029E+00 | -3.2567E+00 | 5.9154E+00 | -7.3568E+00 | 5.8776E+00 | -2.6868E+00 | 5.3028E-01 |
| 11 | -0.96573 | 1.2649E+00 | -4.2018E+00 | 7.4194E+00 | -8.1444E+00 | 5.5197E+00 | -2.1252E+00 | 3.5724E-01 |
| 12 | -2.0337 | 3.3337E-02 | -2.4109E+00 | 4.9966E+00 | -5.0882E+00 | 2.9152E+00 | -9.0534E-01 | 1.195E-01 |
| 13 | -1.4224 | -7.9608E-01 | 8.1215E-01 | -5.1489E-01 | 2.1033E-01 | -5.3805E-02 | 7.8155E-03 | -4.922E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.551 | mm | 0.0062 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (no ray gets through): model chief ray fails near the edge (about 55-60
  deg); image height at 50-55 deg is consistent with IH 2.297.
- Corrected on 2026-12-30: the stop is 0.696 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.934 leads there. At half to two thirds of the field the
  light spot is now 1.5 micrometers (rms radius); before, it was 48.

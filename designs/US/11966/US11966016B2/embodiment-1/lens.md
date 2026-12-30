# Wide-angle lens, 6 elements, 1.782 mm, f/2.4

- lens: US11966016B2/embodiment-1
- source: US11966016B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.782
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.782 mm at f/2.4, with a half field of 60
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.552 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.778 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.778 | air | printed place of the stop |
| 2 | -6.271 | 0.226 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.418 | 0.521 | air | 2 in the patent, asphere |
| 4 | 2.194 | 0.644 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.09 | 0.12 | air | 4 in the patent, asphere |
| 6 | 5.279 | 0.213 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 1.607 | 0.199 | air | 6 in the patent, asphere |
| 8 | -3.58 | 0.614 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.298 | 0.032 | air | 8 in the patent, asphere |
| 10 | -11.064 | 0.502 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.258 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.777 | 0.323 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | 0.64 | 0.543 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.214 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 36.964 | 9.9103E-01 | -1.9122E+00 | 3.4211E+00 | -4.1727E+00 | 2.8072E+00 | -1.0381E+00 | 2.1229E-01 |
| 3 | 4.0678 | 1.304E+00 | -6.1657E-01 | -9.4901E+00 | 7.3716E+01 | -2.2124E+02 | 2.9728E+02 | -1.6043E+02 |
| 4 | -5.3918 | 1.5905E-01 | -3.0749E+00 | 5.1636E+01 | -5.6476E+02 | 3.418E+03 | -1.1019E+04 | 1.4601E+04 |
| 5 | -13.932 | -1.2753E+00 | 4.6147E+00 | -2.2976E+01 | 8.54E+01 | -2.1785E+02 | 2.9561E+02 | -1.6236E+02 |
| 6 | 50.02 | -4.3793E-01 | -1.6404E+00 | 9.481E+00 | -3.222E+01 | 6.3321E+01 | -8.7667E+01 | 6.5949E+01 |
| 7 | -15.05 | 1.7062E-01 | -2.3072E+00 | 1.0545E+01 | -2.7969E+01 | 4.2667E+01 | -3.4919E+01 | 1.2129E+01 |
| 8 | 8.779 | 4.7828E-01 | -1.2094E+00 | 2.8986E+00 | -3.6252E+00 | 1.6573E+00 | 4.6479E-01 | -5.0615E-01 |
| 9 | -4.3093 | 7.3259E-01 | -4.2863E+00 | 9.592E+00 | -1.1795E+01 | 8.7419E+00 | -3.655E+00 | 6.4796E-01 |
| 10 | 65.839 | 9.2224E-01 | -3.2961E+00 | 4.4365E+00 | -2.4596E+00 | -8.5024E-02 | 5.8244E-01 | -1.5263E-01 |
| 11 | -1.631 | 1.3639E+00 | -3.9163E+00 | 5.7412E+00 | -4.8635E+00 | 2.3919E+00 | -6.422E-01 | 7.3727E-02 |
| 12 | -2.3101 | 2.5668E-01 | -3.5858E+00 | 7.3698E+00 | -7.5842E+00 | 4.2306E+00 | -1.2113E+00 | 1.3951E-01 |
| 13 | -1.721 | -9.3948E-01 | 1.046E+00 | -7.14E-01 | 3.033E-01 | -7.9226E-02 | 1.1522E-02 | -6.9878E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.782 | mm | 0.00713 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (no ray gets through): model chief ray fails near the edge (about 55-60
  deg); image height at 50-55 deg is consistent with IH 2.297.
- Corrected on 2026-12-30: the stop is 0.552 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.778 leads there. At half to two thirds of the field the
  light spot is now 4 micrometers (rms radius); before, it was 148.

# Telephoto lens with aspheric surfaces, 5 elements, 18.092 mm, f/2.79

- lens: US12619054B2/embodiment-3
- source: US12619054B2
- example: Embodiment 3, tables 5, 6
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.092
- f_number: 2.79
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by SEKONIX CO., LTD., from the patent "Small lens system". It has 5 elements with
10 even aspheres. The focal length is 18.092 mm at f/2.79, with a half field of 10.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: 6.4846.
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.1601 | 0.4463 | 1.535 / 56 | S2 in the patent, element 1, asphere |
| 2 | 74.941 | 0.05 | air | S3 in the patent, asphere |
| 3 | 4.0675 | 2.3596 | 1.535 / 56 | S4 in the patent, element 2, asphere |
| 4 | -29.8766 | 0.7725 | air | S5 in the patent, asphere |
| 5 | -29.7138 | 1.1143 | 1.634 / 23.9 | S6 in the patent, element 3, stop, asphere |
| 6 | 4.2657 | 2.2759 | air | S7 in the patent, asphere |
| 7 | 30.3676 | 0.5 | 1.567 / 38 | S8 in the patent, element 4, asphere |
| 8 | 11.3462 | 0.467 | air | S9 in the patent, asphere |
| 9 | 14.9531 | 0.6544 | 1.661 / 20.4 | S10 in the patent, element 5, asphere |
| 10 | -43.1282 | 6 | air | S11 in the patent, asphere |
| 11 | infinity | 0.11 | 1.5231 / 55 | S12 in the patent |
| 12 | infinity | 2.0631 | air | S13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.95887 | 3.52837E-03 | -1.40545E-03 | 3.82790E-04 | -6.55010E-05 | 7.17895E-06 | -5.06399E-07 | 2.04767E-08 |
| 2 | -99 | -2.44080E-03 | 6.32684E-04 | 2.56686E-05 | -2.54206E-05 | 4.45855E-06 | -4.33151E-07 | 2.22380E-08 |
| 3 | -0.774349 | -5.61941E-03 | 1.88730E-03 | -2.87149E-04 | 2.90564E-05 | -1.37549E-06 | -3.18335E-08 | 8.01255E-09 |
| 4 | 92.1649 | 8.50030E-04 | -1.03348E-03 | 5.83400E-04 | -1.35156E-04 | 1.88824E-05 | -1.40260E-06 | 3.25951E-08 |
| 5 | 19.8938 | 6.50284E-03 | -4.13264E-03 | 2.24906E-03 | -7.48883E-04 | 1.65947E-04 | -2.35572E-05 | 1.88555E-06 |
| 6 | 0.709562 | 7.75058E-03 | -5.03802E-03 | 3.02298E-03 | -1.09668E-03 | 2.66265E-04 | -3.46771E-05 | 9.19094E-07 |
| 7 | -52.3983 | 7.61718E-03 | -1.10163E-02 | 3.91688E-03 | -1.72065E-04 | -2.17190E-04 | 5.76180E-05 | -5.91436E-06 |
| 8 | 8.52368 | 1.33758E-02 | -1.72497E-02 | 5.17052E-03 | 4.24496E-04 | -5.65052E-04 | 1.27597E-04 | -1.24960E-05 |
| 9 | 12.1789 | 3.06322E-03 | -7.29886E-03 | 1.86909E-03 | -4.72467E-04 | 4.33921E-04 | -2.12453E-04 | 4.75443E-05 |
| 10 | 52.1938 | -2.07262E-03 | -1.82267E-03 | 1.91543E-04 | -1.75780E-04 | 2.53487E-04 | -1.23511E-04 | 2.85949E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.53482E-10 | 0 |
| 2 | -4.59256E-10 | 0 |
| 3 | -3.52717E-10 | 0 |
| 4 | 7.86255E-10 | 0 |
| 5 | -6.39441E-08 | 0 |
| 6 | 1.75374E-07 | 0 |
| 7 | 2.24513E-07 | 0 |
| 8 | 4.39734E-07 | 0 |
| 9 | -4.94497E-06 | 1.76065E-07 |
| 10 | -3.31886E-06 | 1.54964E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: paraxial focus from the last surface, compared with the printed distance to the image |  | 2.0631 | mm | 0.02 | printed | tables and text next to them |
| ih | image height of the chief ray, magnitude | 10.9 deg | 3.528 | mm | 0.0706 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The table calls the coefficients Qcon and prints no normalization radius. Read as Forbes terms
  they blur the axis by more than 0.4 mm; read as plain even powers of r the light of embodiments 1
  and 3 comes together within 1 µm. So they are A4 to A20 here.
- The filter is only named, D263T. Its index 1.5231 and Abbe number 55 are not from the patent.
- **Misprints corrected**: surface 2 (S3 in the patent), A18: 4.59256E-10 is printed, -4.59256E-10
  is used. With the printed numbers the light does not focus; with these it does.
- A second AI compared the numbers with the source and found no mistake.

# Miniature camera lens, 8 elements, 5.332 mm, f/2

- lens: US11880019B2/embodiment-3
- source: US11880019B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.332
- f_number: 2
- half_field_deg: 24.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 5.332 mm at f/2, with a half field of
24.8 degrees.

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
- Half field: 24.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.519 | air | stop in the patent, stop |
| 2 | 1.744 | 0.65 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 12.96 | 0.05 | air | 2 in the patent, asphere |
| 4 | 5.288 | 0.204 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 8.189 | 0.052 | air | 4 in the patent, asphere |
| 6 | 20.446 | 0.229 | 1.6701 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.642 | 0.169 | air | 6 in the patent, asphere |
| 8 | -65.348 | 0.286 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 34.802 | 0.221 | air | 8 in the patent, asphere |
| 10 | 4.613 | 0.36 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 5.489 | 0.369 | air | 10 in the patent, asphere |
| 12 | -10.127 | 0.242 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -8.562 | 0.326 | air | 12 in the patent, asphere |
| 14 | -14.63 | 0.25 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | -5.773 | 0.793 | air | 14 in the patent, asphere |
| 16 | -2.905 | 0.4 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 16.849 | 0.297 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.405 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0109 | 1.694E-02 | -8.7028E-03 | 6.5551E-02 | -1.7264E-01 | 2.6872E-01 | -2.59E-01 | 1.4975E-01 |
| 3 | 37.192 | 1.1024E-02 | -2.0467E-03 | -1.9246E-03 | -9.8004E-04 | -6.1059E-04 | -2.4387E-04 | 2.6584E-04 |
| 4 | 0.35663 | 2.1313E-03 | -3.7904E-03 | -5.5363E-03 | -2.3325E-03 | 3.8775E-04 | 1.0659E-03 | 4.2995E-04 |
| 5 | -138.85 | -5.4164E-02 | 1.9001E-01 | -4.0908E-01 | 6.3062E-01 | -7.2488E-01 | 6.2338E-01 | -3.5674E-01 |
| 6 | -1000 | -5.7512E-02 | 2.9291E-01 | -6.0966E-01 | 9.3821E-01 | -1.0603E+00 | 9.0394E-01 | -5.2809E-01 |
| 7 | 2.7283 | -3.8988E-02 | 2.1063E-01 | -4.7008E-01 | 1.0143E+00 | -1.712E+00 | 2.281E+00 | -1.9565E+00 |
| 8 | -805.34 | 1.7197E-02 | 1.6647E-01 | -3.6147E-01 | 9.1544E-01 | -1.4423E+00 | 1.5999E+00 | -1.1511E+00 |
| 9 | 728.04 | 5.3952E-03 | 1.2577E-01 | -2.2521E-02 | -3.0483E-01 | 1.3774E+00 | -2.9731E+00 | 3.5577E+00 |
| 10 | -22.933 | -1.1214E-01 | 9.247E-02 | -3.7324E-01 | 1.3537E+00 | -3.219E+00 | 4.9176E+00 | -4.5936E+00 |
| 11 | -20.715 | -1.2577E-01 | 4.5697E-02 | -3.2577E-01 | 1.1045E+00 | -2.2362E+00 | 2.7739E+00 | -2.0692E+00 |
| 12 | -8.7766 | -8.9081E-02 | -2.2046E-01 | 8.1556E-01 | -2.3366E+00 | 4.2609E+00 | -4.8868E+00 | 3.3837E+00 |
| 13 | 22.351 | -8.011E-02 | -1.014E-01 | 2.7801E-01 | -4.6313E-01 | 5.471E-01 | -4.3429E-01 | 2.1254E-01 |
| 14 | -991.92 | -1.1291E-01 | -5.9082E-02 | 3.355E-02 | 8.8322E-02 | -1.9182E-01 | 1.9277E-01 | -1.1056E-01 |
| 15 | 3.5515 | -1.0248E-02 | -1.1922E-01 | 1.4717E-01 | -1.2052E-01 | 7.5567E-02 | -3.2165E-02 | 8.0676E-03 |
| 16 | -3.5888 | -7.7608E-02 | 2.4645E-02 | -3.3959E-03 | 4.4793E-04 | -1.0031E-04 | 3.4116E-05 | -3.5898E-06 |
| 17 | -999.91 | -6.5748E-02 | 1.7617E-02 | -4.1626E-03 | 7.4807E-04 | -1.4231E-04 | 2.56E-05 | -2.9741E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -4.7542E-02 | 6.3125E-03 |
| 3 | 8.2102E-06 | 1.6787E-05 |
| 4 | 1.8157E-05 | 2.9891E-05 |
| 5 | 1.1562E-01 | -1.5714E-02 |
| 6 | 1.7866E-01 | -2.6015E-02 |
| 7 | 9.039E-01 | -1.7242E-01 |
| 8 | 4.4991E-01 | -6.9649E-02 |
| 9 | -2.2326E+00 | 5.7162E-01 |
| 10 | 2.3738E+00 | -5.2325E-01 |
| 11 | 8.4789E-01 | -1.4748E-01 |
| 12 | -1.2893E+00 | 2.0808E-01 |
| 13 | -5.5776E-02 | 5.8941E-03 |
| 14 | 3.3353E-02 | -3.9897E-03 |
| 15 | -1.0244E-03 | 5.2175E-05 |
| 16 | 1.3292E-07 | -3.6041E-08 |
| 17 | 2.0189E-07 | 1.3576E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.332 | mm | 0.0213 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.8 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
